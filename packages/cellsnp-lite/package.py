# Copyright 2013-2026 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *


class CellsnpLite(AutotoolsPackage):
    """Efficiently genotype bi-allelic SNPs in single cells."""

    homepage = "https://github.com/single-cell-genetics/cellsnp-lite"
    url = "https://github.com/single-cell-genetics/cellsnp-lite/archive/refs/tags/v1.2.4.tar.gz"

    license("MIT")

    version("1.2.4", sha256="a502d2e1181f482f357c86bb0f80a94719eedb65073e68a2f7ba227b8ce2933b")

    depends_on("htslib@1.10.2:")
    depends_on("zlib-api")
    depends_on("bzip2")
    depends_on("xz")
    depends_on("curl")
    depends_on("openssl")
    depends_on("libdeflate", when="^htslib+libdeflate")

    def url_for_version(self, version):
        return f"https://github.com/single-cell-genetics/cellsnp-lite/archive/refs/tags/v{version}.tar.gz"

    def configure_args(self):
        return [f"--with-htslib={self.spec['htslib'].prefix}"]

    def setup_build_environment(self, env):
        if self.spec.satisfies("^htslib+libdeflate"):
            env.append_flags("LIBS", "-ldeflate")

    @run_after("install")
    def install_test(self):
        """Check that the installed executable starts and reports its version."""
        with working_dir("spack-test", create=True):
            Executable(self.prefix.bin.join("cellsnp-lite"))("--version")
