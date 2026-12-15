# Copyright 2013-2024 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *


class Savvy(CMakePackage):
    """C++ interface and command-line tools for SAV, BCF, and VCF files."""

    homepage = "https://github.com/statgen/savvy"
    url = "https://github.com/statgen/savvy/archive/refs/tags/v2.2.1.tar.gz"

    license("MPL-2.0")

    version("2.2.1", sha256="28188748888c3bd3b2ff635436eb83abd4055de6b0642b2da8ed77b5a1bf8bd4")
    version("2.2.0", sha256="f96585faddeba9dd6bbf22f828ecb9f866cc7075947dd25f89c1a618cb9f3bb5")
    version("2.1.0", sha256="83ebd88c097799b3bbf771dc8ebf6892797ca7a1f49c2d1665d52cfc1bf9e1de")
    version("2.0.1", sha256="730ce5d3e93956235954f9ac8a42ee682fb7548547b6778cf4304cb611e435b3")
    version("2.0.0", sha256="ad5df6225554242cf381c07a989ed0021a716477fb780941f4d4f97974e46c89")
    version("1.3.0", sha256="5fbf25ff0793de769f12d2a9e0a0f0f40dc3d315cbdbcd16fc6ab90949bfa172")
    version("1.2.0", sha256="82faf11665b9150297a4f7d1668df0937a5f6f49f5b8ea0f24f35aa09517c7cf")
    version("1.1.0", sha256="40f5597eec0b23898fa5596ac84d8d78ec305e72ca25a70e62a746e328fa0b00")
    version("1.0.0", sha256="f25cf49463be84ea2b176865b7e3c0a7fdd76d732b7f6bd03bb126e8ef056fa6")
    version(
        "1.0.0-alpha2",
        sha256="10d27e1a3996b8299c0bbc9a3b129255564c50bf88e5eefd21fbc0a308bca495",
    )

    depends_on("cmake@3.2:", type="build")
    depends_on("shrinkwrap@1.2.1:")

    @run_after("install")
    def install_test(self):
        with working_dir("spack-test", create=True):
            Executable(self.prefix.bin.sav)("--version")
