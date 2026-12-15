# Copyright 2013-2024 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *


class Shrinkwrap(CMakePackage):
    """C++ stream buffer wrappers for XZ, gzip, BGZF, and Zstandard."""

    homepage = "https://github.com/jonathonl/shrinkwrap"
    url = "https://github.com/jonathonl/shrinkwrap/archive/refs/tags/v1.2.1.tar.gz"

    license("MIT")

    version("1.2.1", sha256="9bbe3bb717fc78d88f996b2bf4911a58bd7727f13cab2ae346187f08b6ba9764")
    version("1.2.0", sha256="aa15583079c3dfccb118cf36fae9bc6353920b99d0204a9e349dad027b531286")
    version("1.1.0", sha256="833e85bdc41e7bf82a57f0fb52958795fb089f691981d2e3a2b68eee17128082")
    version("1.0.0", sha256="c858b3191608ad737a21fc9e6160f76b0bdf8929bd80e2f6817e862bcd2db01b")
    version(
        "1.0.0-alpha3",
        sha256="53c03f3f3b0e1c00f8e82185f12fd32647b81dd1fd46395f34375ce6fb03e609",
    )
    version(
        "1.0.0-alpha2",
        sha256="78f523440b0af8b13ee4c827e5f706872c6da20ecca67553c4933f8e643f86c9",
    )
    version(
        "1.0.0-alpha",
        sha256="6dbadf5d542d0dda4b50b4968a6f11772f857111d74dd01a55fff8b76f4cc0c3",
    )

    depends_on("cmake@3.2:", type="build")
    depends_on("xz")
    depends_on("zlib")
    depends_on("zstd")

    @run_after("install")
    def install_test(self):
        test_source = """\
#include <shrinkwrap/istream.hpp>
#include <fstream>
#include <string>
int main() {
    std::ofstream out("input.txt");
    out << "shrinkwrap";
    out.close();
    shrinkwrap::istream in("input.txt");
    std::string value;
    in >> value;
    return value == "shrinkwrap" ? 0 : 1;
}
"""

        with working_dir("spack-test", create=True):
            source = "shrinkwrap-test.cpp"
            with open(source, "w", encoding="utf-8") as f:
                f.write(test_source)

            cxx = Executable(self.compiler.cxx)
            cxx(
                source,
                "-std=c++11",
                "-I{0}".format(self.prefix.include),
                "-I{0}".format(self.spec["xz"].prefix.include),
                "-I{0}".format(self.spec["zlib"].prefix.include),
                "-I{0}".format(self.spec["zstd"].prefix.include),
                "-L{0}".format(self.spec["xz"].prefix.lib),
                "-L{0}".format(self.spec["zlib"].prefix.lib),
                "-L{0}".format(self.spec["zstd"].prefix.lib),
                "-llzma",
                "-lz",
                "-lzstd",
                "-o",
                "shrinkwrap-test",
            )
            Executable("./shrinkwrap-test")()
