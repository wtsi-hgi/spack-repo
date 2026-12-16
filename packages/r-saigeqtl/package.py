# Copyright 2013-2023 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *


class RSaigeqtl(RPackage):
    """SAIGEQTL: Scalable and Accurate Expression Quantitative Trait Locus
    Mapping for Single-Cell Studies."""

    homepage = "https://github.com/weizhou0/SAIGEQTL"
    git = "https://github.com/weizhou0/SAIGEQTL.git"

    version("1.0.0", branch="main")

    depends_on("gmake", type="build")

    # Header-only C++ libraries used by the package's VCF reader
    depends_on("savvy", type=("build", "link"))
    depends_on("shrinkwrap", type=("build", "link"))

    depends_on("zlib-api")
    depends_on("zstd")
    depends_on("superlu")
    depends_on("lapack")
    depends_on("blas")

    with default_args(type=("build", "run")):
        depends_on("r@3.5.0:")

        depends_on("r-data-table")
        depends_on("r-dbplyr")
        depends_on("r-dplyr")
        depends_on("r-mass")
        depends_on("r-matrix")
        depends_on("r-nlme")
        depends_on("r-optparse")
        depends_on("r-rcpp@1.0.7:")
        depends_on("r-rcpparmadillo@0.10.7.5:")
        depends_on("r-rcppnumerical")
        depends_on("r-rcppparallel")
        depends_on("r-rhpcblasctl")
        depends_on("r-rsqlite")

        depends_on("r-bh")
        depends_on("r-rcppeigen")


    def patch(self):
        spec = self.spec
        includes = " ".join(
            "-I" + str(p)
            for p in (
                spec["savvy"].prefix.include,
                spec["shrinkwrap"].prefix.include,
                spec["zlib-api"].prefix.include,
                spec["zstd"].prefix.include,
                spec["superlu"].prefix.include,
            )
        )
        libs = " ".join(
            (
                spec["superlu"].libs.ld_flags,
                spec["zstd"].libs.ld_flags,
                spec["zlib-api"].libs.ld_flags,
                spec["lapack"].libs.ld_flags,
                spec["blas"].libs.ld_flags,
            )
        )

        mkv = join_path("src", "Makevars")
        # Replace the cget thirdParty paths with Spack-provided locations
        filter_file(r"-I \.\./thirdParty/cget/include", includes, mkv)
        filter_file(r"-I \.\./thirdParty/cget/lib(64)?\b", "", mkv)
        filter_file(
            r"-L\.\./thirdParty/cget/lib/ -L\.\./thirdParty/cget/lib64/ "
            r"-lsuperlu -lzstd -L\.\./lib64 -llapack",
            libs,
            mkv,
        )


    entry_points = (
        "step1_fitNULLGLMM_qtl.R",
        "step2_tests_qtl.R",
        "step2b_QC_qtl.R",
        "step3_gene_pvalue_qtl.R",
        "makeGroupFile.R",
    )

    @run_after("install")
    def install_entry_points(self):
        mkdirp(self.prefix.bin)
        rscript = join_path(self.spec["r"].prefix.bin, "Rscript")
        for script in self.entry_points:
            dest = join_path(self.prefix.bin, script)
            install(join_path("extdata", script), dest)
            # Upstream shebang runs through pixi; point it at Spack's Rscript
            filter_file(r"^#!.*$", "#!" + rscript, dest)
            set_executable(dest)