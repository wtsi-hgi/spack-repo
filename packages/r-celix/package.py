# Copyright 2013-2026 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *


class RCelix(RPackage):
    """Scalable and accurate single-cell eQTL mapping.

    Celix uses the SAIGEQTL R package to fit generalized Poisson mixed models,
    perform association tests, and process large single-cell genomics data.
    """

    homepage = "https://github.com/weizhou0/SAIGEQTL"
    git = "https://github.com/weizhou0/SAIGEQTL.git"

    license("GPL-2.0-or-later")

    version("20261202", commit="daeb6c6a2012830dcaa20b5136f8d6fbfefade88")

    resource(
        name="savvy",
        git="https://github.com/statgen/savvy.git",
        commit="c437885539d1e2e2a14a42a9cee1a4fd25c06337",
        placement="savvy",
    )

    resource(
        name="shrinkwrap",
        git="https://github.com/jonathonl/shrinkwrap.git",
        commit="03697b55f1efc55bfca0e508d7f483abe717cb28",
        placement="shrinkwrap",
    )

    depends_on("r@3.5:", type=("build", "run"))

    with default_args(type=("build", "run")):
        depends_on("r-bh")
        depends_on("r-data-table")
        depends_on("r-dbplyr")
        depends_on("r-dplyr")
        depends_on("r-mass")
        depends_on("r-matrix")
        depends_on("r-nlme")
        depends_on("r-optparse")
        depends_on("r-rcpp@1.0.7:")
        depends_on("r-rcpparmadillo@0.10.7.5:")
        depends_on("r-rcppeigen")
        depends_on("r-rcppnumerical")
        depends_on("r-rcppparallel")
        depends_on("r-rhpcblasctl")
        depends_on("r-rsqlite")

    depends_on("blas")
    depends_on("lapack")
    depends_on("superlu")
    depends_on("zlib")
    depends_on("zstd")

    def patch(self):
        savvy_include = join_path(self.stage.source_path, "savvy", "include")
        shrinkwrap_include = join_path(self.stage.source_path, "shrinkwrap", "include")
        superlu_include = self.spec["superlu"].prefix.include
        zstd_include = self.spec["zstd"].prefix.include

        filter_file(
            "-I ../thirdParty/cget/include",
            f"-I{savvy_include} -I{shrinkwrap_include} "
            f"-I{superlu_include} -I{zstd_include}",
            "src/Makevars",
            string=True,
        )

        lapack_flags = self.spec["lapack"].libs.ld_flags
        blas_flags = self.spec["blas"].libs.ld_flags
        superlu_flags = self.spec["superlu"].libs.ld_flags
        zstd_flags = self.spec["zstd"].libs.ld_flags
        filter_file("-lsuperlu", superlu_flags, "src/Makevars", string=True)
        filter_file("-lzstd", zstd_flags, "src/Makevars", string=True)
        filter_file(
            "-L../lib64 -llapack",
            f"{lapack_flags} {blas_flags}",
            "src/Makevars",
            string=True,
        )

    @run_after("install")
    def install_test(self):
        rscript = Executable(join_path(self.spec["r"].prefix.bin, "Rscript"))
        rscript("-e", 'library("SAIGEQTL")')
