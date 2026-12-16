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

    depends_on("cmake@3.2:", type="build")
    depends_on("shrinkwrap@1.2.1:")

    @run_after("install")
    def install_test(self):
        with working_dir("spack-test", create=True):
            Executable(self.prefix.bin.sav)("--version")
