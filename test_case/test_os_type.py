import os.path
import shutil

import pytest

from webdrivermanager_cn import ChromeDriverManager
from webdrivermanager_cn.core.os_manager import OSSystemType

base_path = os.getcwd()

@pytest.mark.parametrize('mirror', ['ali', 'huawei'])
class TestOSTypeByChromeNewVersion:

    @staticmethod
    def teardown_method(mirror):
        shutil.rmtree(os.path.join(base_path, '.webdriver'))

    def test_download_win32(self, mirror):
        driver = ChromeDriverManager(
            os_info=OSSystemType.win_x86,
            path=base_path,
        )
        if mirror == 'ali':
            driver.set_ali_mirror()
        elif mirror == 'huawei':
            driver.set_huawei_mirror()
        path = driver.install()
        assert os.path.exists(path), "chromedriver 下载失败"
        assert 'chromedriver-win32' in path, "chromedriver 下载错误"

    def test_download_win64(self, mirror):
        driver = ChromeDriverManager(
            os_info=OSSystemType.win_x64,
            path=base_path,
        )
        if mirror == 'ali':
            driver.set_ali_mirror()
        elif mirror == 'huawei':
            driver.set_huawei_mirror()
        path = driver.install()
        assert os.path.exists(path), "chromedriver 下载失败"
        assert 'chromedriver-win64' in path, "chromedriver 下载错误"

    def test_download_macos_intel(self, mirror):
        driver = ChromeDriverManager(
            os_info=OSSystemType.mac_x64,
            path=base_path,
        )
        if mirror == 'ali':
            driver.set_ali_mirror()
        elif mirror == 'huawei':
            driver.set_huawei_mirror()
        path = driver.install()
        assert os.path.exists(path), "chromedriver 下载失败"
        assert 'chromedriver-mac-x64' in path, "chromedriver 下载错误"

    def test_download_macos_arm(self, mirror):
        driver = ChromeDriverManager(
            os_info=OSSystemType.mac_arm,
            path=base_path,
        )
        if mirror == 'ali':
            driver.set_ali_mirror()
        elif mirror == 'huawei':
            driver.set_huawei_mirror()
        path = driver.install()
        assert os.path.exists(path), "chromedriver 下载失败"
        assert 'chromedriver-mac-arm64' in path, "chromedriver 下载错误"

    def test_download_linux(self, mirror):
        driver = ChromeDriverManager(
            os_info=OSSystemType.linux_x64,
            path=base_path,
        )
        if mirror == 'ali':
            driver.set_ali_mirror()
        elif mirror == 'huawei':
            driver.set_huawei_mirror()
        path = driver.install()
        assert os.path.exists(path), "chromedriver 下载失败"
        assert 'chromedriver-linux64' in path, "chromedriver 下载错误"

