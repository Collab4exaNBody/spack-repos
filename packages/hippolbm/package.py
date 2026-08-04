from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack.package import *

import os
import shutil

class Hippolbm(CMakePackage):
    """HippoLNM is a LBM Simulation Code.
		"""

    homepage = "https://github.com/Collab4exaNBody/hippoLBM"
    git = "https://github.com/Collab4exaNBody/hippoLBM.git"

    version("main", branch='main')
    version("0.3.2", tag='v0.3.2', preferred=True ) 
    version("0.3.1", tag='v0.3.1') 
    version("0.3.0", tag='v0.3.0') 	
    version("0.1.0", tag='v0.1.0') 

    variant("cuda", default=False, description="Support for GPU")

    depends_on("cmake@3.27.9:")
    depends_on("yaml-cpp@0.6.3")
    depends_on("openmpi")
    depends_on("onika+cuda", when="+cuda")	
	
# main
    depends_on("onika@main", when="@main")
    depends_on("onika@v1.1.0", when="@0.3.2")
    depends_on("onika@v1.1.0", when="@0.3.1")
    depends_on("onika@v1.1.0", when="@0.3.0")
    depends_on("onika@v1.0.4", when="@0.1.0")
    build_system("cmake", default="cmake")

    def setup_run_environment(self, env):
        env.set('hippoLBM_DIR', self.prefix)


    def cmake_args(self):
        args = []
        return args
