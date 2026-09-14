from typing import Union, Optional

from webdrivermanager_cn.core.driver import DriverManager, DriverType
from webdrivermanager_cn.core.mirror_manager import MirrorType
from webdrivermanager_cn.core.os_manager import OSSystemType
from webdrivermanager_cn.core.version_manager import ChromeDriverVersionManager


class ChromeDriver(DriverManager):
    def __init__(
            self,
            version='latest',
            path=None,
            mirror_type: Union[MirrorType, None] = None,
            os_info: Optional[OSSystemType] = None
    ):
        super().__init__(
            driver_name=DriverType.chrome,
            version=version,
            root_dir=path,
            mirror_type=mirror_type,
        )
        self.__os_info = os_info

    @property
    def download_url(self) -> str:
        new_version = self.version_manager.is_new_version
        mirror = self.mirror.mirror_url(new_version).value
        if self.mirror.is_huawei or (self.mirror.is_ali and not new_version):
            url = f'{mirror}/{self.download_version}/{self.get_driver_name}'
        else:
            url = f'{mirror}/{self.download_version}/{self.os_info}/{self.get_driver_name}'
        self.log.debug(f'拼接下载url {self.mirror_type} - {url}')
        return url

    @property
    def version_manager(self):
        return ChromeDriverVersionManager(version=self.driver_version)

    @property
    def get_driver_name(self) -> str:
        name = f"chromedriver-{self.os_info}.zip"
        return name if self.version_manager.is_new_version else name.replace('-', '_')

    @property
    def os_info(self):
        if self.__os_info:
            os_type, sys_type = self.__os_info.value.split('-')
        else:
            os_type = self.os_manager.get_os_name.value
            if self.os_manager.is_mac:
                sys_type = 'arm' if self.os_manager.get_mac_framework else 'x64'
            else:
                sys_type = 'x64' if self.os_manager.get_os_architecture == 64 else 'x86'
        is_new_version = self.version_manager.is_new_version
        if os_type == 'mac':
            # chromedriver 新版本命名为 mac-arm64/mac-x64，旧版本为 mac64_m1/mac64
            if sys_type == 'arm':
                os_info = 'mac-arm64' if is_new_version else 'mac64_m1'
            else:
                os_info = 'mac-x64' if is_new_version else 'mac64'
        elif os_type == 'win':
            os_info = 'win64' if is_new_version and sys_type == 'x64' else 'win32'
        else:
            os_info = 'linux64'
        self.cache_manager.os_name = os_info
        self.log.debug(f'os_info: {os_info}')
        return os_info
