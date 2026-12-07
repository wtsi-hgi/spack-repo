# Copyright 2013-2023 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *

class RPcaforqtl(RPackage):
	"""PCA for hidden variable inference in QTL mapping"""
	
	homepage = "https://github.com/heatherjzhou/PCAForQTL"
	git = "https://github.com/heatherjzhou/PCAForQTL"

	version("2023-01-25", commit="b8f7d09e77cb5b50dd712ad99f3fbccab899b73d")

	depends_on("r-ggplot2", type=("build", "run"))
