#!/usr/bin/env python3
import argparse, asyncio, time, json
from pathlib import Path
import aiohttp

async def check(proxy, target, timeout):
    started=time.perf_counter()
    try:
        async with aiohttp.ClientSession(timeout=aiohttp.ClientTimeout(total=timeout)) as session:
            async with session.get(target, proxy=proxy if proxy.startswith('http') else 'http://'+proxy) as r:
                await r.text()
                ms=round((time.perf_counter()-started)*1000)
                return {'proxy':proxy,'ok':r.status<500,'status':r.status,'latency_ms':ms}
    except Exception as e:
        return {'proxy':proxy,'ok':False,'error':type(e).__name__}

async def main_async(args):
    proxies=[x.strip() for x in Path(args.file).read_text().splitlines() if x.strip() and not x.startswith('#')]
    sem=asyncio.Semaphore(args.concurrency)
    async def bound(p):
        async with sem: return await check(p,args.target,args.timeout)
    results=await asyncio.gather(*(bound(p) for p in proxies))
    good=sorted([r for r in results if r.get('ok')], key=lambda x:x.get('latency_ms',999999))
    print(json.dumps({'total':len(results),'alive':len(good),'results':results}, indent=2))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('file'); ap.add_argument('--target',default='https://httpbin.org/ip'); ap.add_argument('--timeout',type=float,default=8); ap.add_argument('--concurrency',type=int,default=25)
    args=ap.parse_args(); asyncio.run(main_async(args))
if __name__=='__main__': main()
