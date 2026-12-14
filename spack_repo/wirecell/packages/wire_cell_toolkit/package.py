# Copyright 2013-2022 Lawrence Livermore National Security, LLC and other
# Spack Project Developers. See the top-level COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack.package import *
from spack_repo.builtin.build_systems.generic import Package
from spack_repo.builtin.build_systems.cuda import CudaPackage
import re
import os

class WireCellToolkit(Package, CudaPackage):
    """Toolkit for Liquid Argon TPC Reconstruction and Visualization ."""

    homepage = "https://wirecell.github.io/"
    url      = "https://github.com/WireCell/wire-cell-toolkit/archive/refs/tags/0.23.0.tar.gz"
    git      = "https://github.com/WireCell/wire-cell-toolkit.git"

    license("LGPLv3")

    maintainers = ['brettviren']

    version("master",  branch="master")

    # major developer branches
    version("porting", branch="apply-pointcloud")
    version("spng",    branch="spng")

    version("0.38.3", sha256="fff1b133bec2e624c9b0cc6b7110c6cc12a1160eefc6b6edf6f15e05e2c2abae")
    version("0.38.2", sha256="f737367e30297e97e1d6ab3e5f65eb6e4a51490eb9892ebbb1140dce1f3c039b")
    version("0.38.1", sha256="544ab9a80427e9e97ad6441c093cf2c5e29c46995c730c91e2d47c09445e7286")
    version("0.38.0", sha256="14f3ab9b31feb8cce85b7865b3d1817a35fec73df14bf4165131550910fff8fc")

    version("0.37.1", sha256="8b43aa354637670372e8e22bb3270ec2667fbf3ec2ac0f2a73a8f3a2d6e42f3e")
    version("0.37.0", sha256="3951eaaeac284b993931329410c987d05bc9942defc8a9b3f24d5b0d66b32fe6") 

    version("0.36.1", sha256="a3062e7f7027cdb94fe6fde39e41627717793266a5ba3875c39139a3c05dd1f4")

    version("0.35.0", sha256="3fc7c3eab905222a4aaaa9d6c927e668fd87477e2efac3a1ef04f43a0119ee98")

    version("0.34.3", sha256="32ddc7ba1dd2ee0ad8f91fe5bdfee517d9a56f1ae8ad04c190390e6c028c601b")
    version("0.34.2", sha256="ec4fd8b9453b1ebcbcc063a9d7857f8c7368234dd7ea75fb527ad6928481060a") 

    version("0.33.0", sha256="8b70afeb4630a9d25ec6734e16c1d9b649357a20bdabb8b3f891a82d673fe78d")

    version("0.32.2", sha256="f831e7f83f7611f9baedce63d113f74aa0def0e5d8dc67a4cc3ee92da1562407")
    version("0.32.1", sha256="17593baa92354357b6d16c42bfd95e7b47fb8f5c606be7eccb2099b7bab41492")

    version("0.30.7", sha256="7e8d82203ae4b1af97897d2bc0271a7c0bc4bfa22267f2378710471bd04cfc2a")
    version("0.30.5", sha256="f665adf8e75af2ea26176acdae56816db6c1af2ecc86c405c49ab43c6a25e0b2")
    version("0.30.4", sha256="5971364fb1a9b4c52abaeb563c8cc8742c912d6c7c57948de0cb76acd202127b")
    version("0.30.3", sha256="cc95044a9de15cab33992084de94e07716a5c14cf2d3486b993c6ef6bad57027")
    version("0.30.2", sha256="51cf692a9687e3124439ce824597c47e8dea38d7178161e3717602c330d74dc2")
    version("0.30.1", sha256="cefef542978a1a10360e0b90532cde72a67763c2d2d3e8e1b39873ea61b36f45")
    version("0.30.0", sha256="e5a5860145a821ce11d3040d71f7fb2bbfd3776820cd3808fd0cbaf33b401700")

    version("0.29.6", sha256="3929940ec46ffeb4d4c99466e5b7ee488199d2f60d5b0d5322febd61b8286924")
    version("0.29.5", sha256="2a16ae4b4e69bb570d79881f32ceb4868d2a9a16699419dd097765d45da06d03")
    version("0.29.4", sha256="b2dcadc73b0945adbedf8fcaa0c81e0d0c400314514ae399a79b97e45d149415")
    version("0.29.3", sha256="c8c9319cd5abe72db5bb9d5799b5463af3e996a551e17db10fd56281a36e7387")
    version("0.29.2", sha256="7ca719da56d89dbe9ebcbb5755bbce99719a8cababb99aea8e24502f27c95e25")
    version("0.28.0", sha256="62f07ad8bf726ef8aaec428a84cae0ca61ca7b33d5c58f35d2c056f342fdc22c")
    version("0.27.1", sha256="a8410a9e0524570e811f5cca2ea9fc636e48c048a5e67c5cee567b935515e176")
    version("0.27.0", sha256="c4d1dc438b685bc54004425922f9435d8cb7f928a6b080b910cff021392571b2")
    version("0.26.0", sha256="8ad495ef1fb8ca94ee02d77ab9b3873b278bfdce87fc3c2d4dccb8afb8aef41a")
    version("0.25.3", sha256="e92b39335bc3faa1548db95a17fac5462363b4b9b636aaa427044e4a9b51d194")
    version("0.25.2", sha256="aac849da29092d3397f0130f45c499703496188ad74bd347a3bd154fe23f245d")
    version("0.25.1", sha256="c236758a70fd459824f2f769b1e4e146e8f75965833a5aa8a81f0cf08044f9d6")
    version("0.24.3", sha256="040d819a3a81b953a42c8b4bb898acf6978cee45beea0361a2f3cdb602a6028c")
    version("0.24.2", sha256="ee8fe70f8ead7b7456bbcd791d8bf1a1cf22c6674df503fb9f93c1d33bfd2a1a")
    version("0.24.1", sha256="0467a4dff51abac3661aa99c5f3cc5de1ba1607a7f357631a2fbf7dcdf01c8a9")
    version("0.24.0", sha256="2a3a62089b40ee1baccdfaf320d3730eed8d301337a616eeb3186097996f3431")
    version("0.23.0", sha256="53712dd4bfea79900fc86eee44779cdd9644be29354569f2b4368a7841a62b57")
    version("0.22.0", sha256="d6c7b4f805fc5d4fbdd4ab0d0b72e3e92a96d458fbc3a03fefed96d0b252931b")
    version('0.21.0', sha256='85c8eed3fcc1637b1d7c1edc0bfb54f0a37c2b9e3bac4f4a3e72b76de4753dd1')
    version('0.20.0', sha256='7bef9a3709a2f66a1ade5bc942ec7be3449743016ca03d9ff7bd7c8067cbd2cb')
    version('0.19.1', sha256='6b7082ce87e5f433a787ef9a7454f6033d359b0a8d854942181db9fcbb0c5e21')
    version('0.19.0', sha256='8262d313ec8f957b399dfa1bdca268d61110eea946c836fd19440d3764aa43ea')
    version('0.18.0', sha256='9a659d2ac96cff0166c1e78574734981ed1fabe039a2f02376a8b3f04653b6b3')
    version('0.17.1', sha256='4abb1bf16a59815e1702c6c53238c6790ec0872a58f51fd2fc44866419b597e5')

    # ----------

    # see eg https://github.com/spack/spack/blob/develop/var/spack/repos/builtin/packages/boost/package.py
    variant(
        "cxxstd",
        default="17",
        values=("17", "20", "23"),
        multi=False,
        sticky=True,
        description="C++ standard",
    )

    # Suggested.  optional but default=True
    variant('tbb', default=True,
            description='Add support for multi-thread execution using TBB')

    # Optional, default=False
    variant('cppjsonnet', default=False,
            description='Use slower C++ Jsonnet instead of Go Jsonnet')
    variant('hdf', default=False,
            description='Add support for HDF5')
    variant('root', default=False,
            description='Add support for ROOT')    
    variant('glpk', default=False,    
            description='Add support for GLPK')
    variant('torch', default=False,
            description='Add support for libtorch')
    variant('cuda', default=False,
            description='Add support for CUDA')
    variant('python', default=False,
            description='Build the pyutil (WCPPyUtil) package, which embeds libpython')
    variant('emacs', default=False,
            description='Add support for Emacs for documentation building')

    # new requirements for compilers-as-nodes
    depends_on('c', type=('build',))
    depends_on('cxx', type=('build',))

    # just for build time (for waf/wcb)
    depends_on('python', type=('build',))
    depends_on('pkgconfig', type=('build',))

    # +python builds WCPPyUtil, which embeds libpython -- so python is then also
    # a link/run dependency (headers + libpython), not just a build tool.
    depends_on('python', when='+python')

    # Required

    # Need explicit dependence on zlib so path is included in PKG_CONFIG_PATH
    depends_on('zlib')

    depends_on('wire-cell-data')

    depends_on('eigen @3.4.0:')

    depends_on('spdlog @1.9.2:') # fmt v9+ is used by spdlog v1.11.0+, more below.

    # Spack builds spdlog against an "external" fmtlib and does not build
    # against spdlog's bundled fmtlib.  This means the version of fmtlib is
    # exposed to the application and spack will tend to use the most recent
    # available.  fmtlib made an API change at v9 that breaks the ability for it
    # to implicitly use ostream insertion operator<<'s.  The new API requires
    # new application code and that code is not compatible with pre-v9 fmtlib.
    # So a mutually-exclusive line in the version sand is required.

    # use of operator<<() is implicit 
    depends_on('fmt @:8.1.1', when='@:0.27.1')  
    # need specialization based on ostream_formatter
    depends_on('fmt @9.0.0:', when='@0.28.0:')  

    depends_on('fftw @3.3.10: ~mpi')
    ## seems jsoncpp builder only supports this variant up to 1.9.2???
    #depends_on('jsoncpp @1.9.4: cxxstd=17')
    depends_on('jsoncpp @1.9.4:')

    # In principle, we can form the list of Boost libs to build based
    # on the list that WCT's waf-tools/wcb.py uses to check for Boost
    # dependencies.  However, beware that developers building against
    # a "full" Boost can add dependency on new Boost libs without
    # noticing that wcb.py does not test for them.  For some details
    # on this issue, see:
    # https://github.com/WireCell/wire-cell-spack/issues/4
    boost_libs = 'date_time exception filesystem graph iostreams math program_options regex serialization system thread'.split()
    boost_variants = '+'.join(boost_libs)

    # Forward WCT's cxxstd to the C++ dependencies that expose it (the usual loop).
    # ROOT is intentionally left UNPINNED on opengl: it pulls a second llvm, but
    # edepsim needs root +opengl for Eve, so that choice is left to edepsim / the
    # consuming environment rather than asserted (either way) by WCT.
    for std in ("17", "20", "23"):
        depends_on(f"boost @1.80.0: cxxstd={std} +{boost_variants}", when=f"cxxstd={std}")
        depends_on(f"root @6.28.04: +tmva+minuit+python+fftw+spectrum cxxstd={std}",
                   when=f"cxxstd={std} +root")

    # Boost 1.89.0 removed the Boost.System config test header that WCT's
    # build still probes for.  Releases 0.36.1 and older need this patch to
    # build against such a Boost.  Newer WCT releases handle it natively.
    patch("remove-boost-system-config-test.patch",
          when="@:0.36.1 ^boost@1.89.0:")

    # We need one or the other.
    depends_on('jsonnet @0.19.1: +python', when='+cppjsonnet')
    depends_on('go-jsonnet @0.19.1: +python +shared', when='~cppjsonnet')

    # used to build documentation.
    depends_on('emacs', when='+emacs')

    # future me: torch bundles its own fmt which can lead to subtle compile/link
    # order problems seen in SPNG at least when it is a different version that
    # the external fmt.  We may need to face this when we merge SPNG.

    # +torch links libtorch. When WCT itself is ~cuda we intentionally do NOT
    # pin py-torch's cuda variant: libtorch dispatches CUDA at runtime, so a
    # CUDA-enabled libtorch links fine into a non-CUDA WCT build.  This lets an
    # environment provide `py-torch+cuda` (built with a CUDA-compatible host
    # compiler, e.g. gcc@12) while WCT stays on gcc@15/C++23 without itself
    # becoming an nvcc-compiled CudaPackage -- which CUDA 12.x forbids under
    # gcc@15 (CudaPackage: conflicts %gcc@15: when %cuda@:12.9).
    depends_on('py-torch', when='+torch')
    # When WCT is built +cuda it DOES compile its own device code, so it must
    # match py-torch's cuda flavor and forward the compute capability.  This
    # path requires a CUDA-compatible host compiler for WCT itself.
    # Apparently must exhaustively forward all compute capability versions.
    # This follows how the ams package does things.
    with when("+cuda"):
        depends_on('cuda')
        with when("+torch"):
            depends_on("py-torch+cuda")
            for cc in CudaPackage.cuda_arch_values:
                depends_on(f"py-torch +cuda cuda_arch={cc}",
                           when=f"cuda_arch={cc}")


    # Suggested:

    # The packaging is named intel-tbb, it "provides" tbb.
    # Not sure what sets this minimum version but WCT's README has it listed as such.
    depends_on('tbb @2021.1.1:', when='+tbb')


    # Optional:

    # ROOT (for wire-cell-toolkit/root) is declared in the cxxstd loop above so its
    # C++ standard tracks WCT's; see the note there about opengl.

    depends_on('hdf5 ~mpi+threadsafe', when='+hdf')

    # Went to depending on only the hdf5 library at 0.29.1
    # git tag --contains 7ce7b362b8cd1b79be3bf6a68620534e2764e764
    depends_on('h5cpp ~mpi', when='@:0.29.0 +hdf')

    # glpk is needed for wire-cell-toolkit/patrec
    depends_on('glpk', when='+glpk')  

    # TODO: cuda, torch, zmq

    # ----------
    #add version.txt needed when not doing git checkout
    def patch(self):
        with open("version.txt", "w") as version_file:
            version_file.write(f"{self.version}\n")

    def install(self, spec, prefix):

        # A version.txt is supposed to be made as part of the release process
        # but apparently we often/always fail to do it so generate it here based
        # on spack's version string when it's a release and if the source is not
        # under git control.  
        # https://github.com/WireCell/wire-cell-spack/issues/22
        version_str = str(self.spec.version)
        is_release = bool(re.fullmatch(r'[\d.]+', version_str))
        has_git = os.path.isdir(os.path.join(self.stage.source_path, '.git'))

        if is_release and not has_git:
            with open(os.path.join(self.stage.source_path, 'version.txt'), 'w') as f:
                f.write(version_str + '\n')
        

        cfg = ["wcb", "configure", "--prefix="+prefix]

        # Prior to and including 0.27.1 the C++ std was hard-wired in the
        # wscript.  After finding out that FNALssi folk were forced to grub
        # around in build/c4che/_cache.py to change it, a nicer way was added
        # that can be more easily hooked in to the quasi standard "cxxstd"
        # variant.  
        # if not spec.satisfies("@:0.27.1"):
        #     cfg += ["--cxxstd="+spec.variants["cxxstd"].value]

        cfg += [
            "--boost-mt",
            "--boost-libs=" + spec['boost'].prefix.lib,
            "--boost-includes=" + spec['boost'].prefix.include,
        ]

        if 'tbb' in spec:
            cfg += ['--with-tbb=' + spec['tbb'].prefix ]

        if 'root' in spec:
            cfg += ['--with-root=' + spec['root'].prefix ]

        if 'triton' in spec:
            cfg += ['--with-triton=' + spec['triton'].prefix ]
            cfg += ['--with-grpc=' + spec['grpc'].prefix ]

        # one or the other assured by +/~cppjsonnet?
        if 'jsonnet' in spec:
            jsonnet = 'jsonnet'
            jsonnet_libs = 'jsonnet'
        else:
            jsonnet = 'go-jsonnet'
            jsonnet_libs = 'gojsonnet'
        cfg += [
            "--with-jsonnet=" + spec[jsonnet].prefix,
            "--with-jsonnet-lib=" + spec[jsonnet].prefix.lib,
            "--with-jsonnet-libs=" + jsonnet_libs,
            "--with-jsonnet-include=" + spec[jsonnet].prefix.include,
        ]

        # for now, explicitly turn this off to make sure some random cuda
        # install on the host isn't picked up.
        if spec.satisfies('+cuda'):
            tdir = join_path(self.spec["cuda"].prefix, "targets",
                             f"{self.spec.target.family}-{self.spec.architecture.platform}")
            cfg += [ f'--with-cuda={tdir}' ]
        else:
            cfg += [ "--with-cuda=no" ]

        if spec.satisfies('+torch'):
            torchbase = "{0}/lib/python{1}/site-packages/torch".format(
                spec['py-torch'].prefix, spec['python'].version.up_to(2))

            cfg.append( "--with-libtorch={0}".format(torchbase) )
            cfg.append( "--with-libtorch-include={0}/include,{0}/include/torch/csrc/api/include".format(torchbase) )

        else:
            cfg.append( "--with-libtorch=no" )

        # +python builds the WCPPyUtil package (pyutil/), which embeds libpython.
        # Pass explicit paths rather than relying on wcb's default probe (which
        # hardwires the 'python3.11' lib name and a pkg-config lookup): give the
        # version-correct include subdir (include/pythonX.Y) and lib name so wcb
        # finds this spack python, sets INCLUDES_PYTHON, and keeps pyutil.
        # ~python passes --with-python=no so INCLUDES_PYTHON stays unset and wcb
        # drops pyutil (and clus builds without WCPPyUtil).
        if spec.satisfies("@0.35:"):
            if spec.satisfies('+python'):
                pyver = spec['python'].version.up_to(2)
                cfg += [
                    "--with-python={0}".format(spec['python'].prefix),
                    "--with-python-include={0}/python{1}".format(spec['python'].prefix.include, pyver),
                    "--with-python-lib={0}".format(spec['python'].prefix.lib),
                    "--with-python-libs=python{0}".format(pyver),
                ]
            else:
                cfg += ["--with-python=no"]

        # The --notests flag is vestigial in more recent versions but doesn't
        # hurt to keep it in order to avoid making version dependency code here.
        # Tests are always built. To actually run them: ./wcb --tests .
        # Developers should be running tests.  Running them during an install
        # does not add much value.
        bld = ["wcb", "--notests"]
        ins = ["wcb", "install"]

        python = which("python")
        python(*cfg)
        python(*bld)
        python(*ins)

    def setup_run_environment(self, env):
        env.prepend_path("WIRECELL_PATH", self.prefix.share.wirecell);

