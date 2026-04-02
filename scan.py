import asyncio
from bleak import BleakScanner, BleakClient

async def main():
    scan_results = await BleakScanner.discover(return_adv=True)
    devices = sorted(scan_results.values(), key=lambda x: x[1].rssi, reverse=True)
    for d, adv in devices:
        if d.name in ('Koya', 'Aerloom'):
            print(f"{d.address} : {d.name} : {adv.manufacturer_data[2463].decode()} : {adv.rssi}")

asyncio.run(main())
