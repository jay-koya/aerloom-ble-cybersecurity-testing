import asyncio
from bleak import BleakScanner, BleakClient

address = "D68B3C5E-B0A7-3A05-2DCD-8CBA4A4C35C2"

async def main():
    async with BleakClient(address) as client:
        for service in client.services:
            print(f'[Service] {service}')

            for char in service.characteristics:
                print(f'  [Characteristic] {char}')

                for descriptor in char.descriptors:
                    print(f'    [Descriptor] {descriptor}')

asyncio.run(main())
