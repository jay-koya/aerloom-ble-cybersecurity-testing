import asyncio
import logging
from smpclient import success, error
from smpclient import SMPClient
from smpclient.transport.ble import SMPBLETransport

import smpclient.requests.file_management
import smpclient.requests.image_management
import smpclient.requests.os_management
import smpclient.requests.settings_management
import smpclient.requests.shell_management
import smpclient.requests.statistics_management
import smpclient.requests.zephyr_management

logging.getLogger().setLevel(logging.ERROR)

address = 'D68B3C5E-B0A7-3A05-2DCD-8CBA4A4C35C2'

request_list = {
    'FileUpload': smpclient.requests.file_management.FileUpload(off=0, name='test.txt', len=11, data=b'Hello, World'),
    'FileDownload': smpclient.requests.file_management.FileDownload(off=0, name='test.txt'),
    'FileStatus': smpclient.requests.file_management.FileStatus(name='test.txt'),
    'FileHashChecksum': smpclient.requests.file_management.FileHashChecksum(name='test.txt', type="sha256", off=0, len=11),
    'SupportedFileHashChecksumTypes': smpclient.requests.file_management.SupportedFileHashChecksumTypes(),
    'FileClose': smpclient.requests.file_management.FileClose(),

    'ImageStatesRead': smpclient.requests.image_management.ImageStatesRead(),
    'ImageStatesWrite': smpclient.requests.image_management.ImageStatesWrite(hash=b'}JA\xf88i\xd3U\xd5n\xad[\xd4\xdes\xe0\xa5\xc2\x00vg\xe5;`\x1a\xd8\xd3h\xbdb\x14\x97'),
    'ImageUploadWrite': smpclient.requests.image_management.ImageUploadWrite(off=0, data=b'Hello, World'),
    'ImageErase slot 0': smpclient.requests.image_management.ImageErase(slot=0),
    'ImageErase slot 1': smpclient.requests.image_management.ImageErase(slot=1),

    'EchoWrite': smpclient.requests.os_management.EchoWrite(d=b'Hello, World'),
    # 'ResetWrite': smpclient.requests.os_management.ResetWrite(),
    'TaskStatisticsRead': smpclient.requests.os_management.TaskStatisticsRead(),
    'MemoryPoolStatisticsRead': smpclient.requests.os_management.MemoryPoolStatisticsRead(),
    'DateTimeRead': smpclient.requests.os_management.DateTimeRead(),
    'DateTimeWrite': smpclient.requests.os_management.DateTimeWrite(datetime='2026-01-01T00:00:00'),
    'MCUMgrParametersRead': smpclient.requests.os_management.MCUMgrParametersRead(),
    'OSApplicationInfoRead': smpclient.requests.os_management.OSApplicationInfoRead(),
    'BootloaderInformationRead': smpclient.requests.os_management.BootloaderInformationRead(),

    'ReadSetting': smpclient.requests.settings_management.ReadSetting(name='test'),
    'WriteSetting': smpclient.requests.settings_management.WriteSetting(name='test', val=b'Hello, World'),
    'DeleteSetting': smpclient.requests.settings_management.DeleteSetting(name='test'),
    'CommitSettings': smpclient.requests.settings_management.CommitSettings(),
    'SaveSettings': smpclient.requests.settings_management.SaveSettings(),

    'Execute': smpclient.requests.shell_management.Execute(argv=['test']),

    'GroupData': smpclient.requests.statistics_management.GroupData(name='test'),
    'ListOfGroups': smpclient.requests.statistics_management.ListOfGroups(),

    # 'EraseStorage': smpclient.requests.zephyr_management.EraseStorage(),
}

async def main():
    async with SMPClient(SMPBLETransport(), address) as client:
        for req in request_list:
            response = await client.request(request_list[req])
            # print(response)
            if error(response):
                if hasattr(response, 'rc') and response.rc == 8:
                    print(f'{req}: disabled')
                elif hasattr(response, 'err'):
                    print(f'{req}: enabled')
                    # print(f'{req} error: {response.err=}')
            else:
                print(f'{req}: enabled')
                print(f'{req}: {response=}')

if __name__ == "__main__":
    asyncio.run(main())
