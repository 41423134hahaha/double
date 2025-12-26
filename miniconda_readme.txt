conda create -p ./envs/pyfmi_env python=3.13
conda activate ./envs/pyfmi_env
conda install -c conda-forge pyfmi
conda install -c conda-forge flask flask_cors bs4 lxml pelican markdown gevent

remove and recreate

conda remove -n pyfmi_env --all
conda create -n pyfmi_env python=3.13
conda activate pyfmi_env
conda install -c conda-forge flask flask_cors bs4 lxml pelican markdown gevent

(base) Y:\>conda env list
# conda environments:
#
                       Y:\envs\cmsimde
base                 * y:\miniconda3

(base) Y:\>conda activate y:\envs\cmsimde
(cmsimde) Y:\>

(cmsimde) Y:\tmp\cad2025>conda list
# packages in environment at y:\envs\cmsimde:
#
# Name                     Version          Build               Channel
anyio                      4.9.0            pyh29332c3_0        conda-forge
beautifulsoup4             4.13.4           pyha770c72_0        conda-forge
blinker                    1.9.0            pyhff2d567_0        conda-forge
bs4                        4.13.4           hd8ed1ab_0          conda-forge
bzip2                      1.0.8            h2bbff1b_6
ca-certificates            2025.7.14        h4c7d964_0          conda-forge
cffi                       1.17.1           py313ha7868ed_0     conda-forge
click                      8.2.1            pyh7428d3b_0        conda-forge
colorama                   0.4.6            pyhd8ed1ab_1        conda-forge
docutils                   0.21.2           pyhd8ed1ab_1        conda-forge
exceptiongroup             1.3.0            pyhd8ed1ab_0        conda-forge
expat                      2.7.1            h8ddb27b_0
feedgenerator              2.2.0            pyh7428d3b_1        conda-forge
flask                      3.1.1            pyhd8ed1ab_0        conda-forge
flask_cors                 4.0.0            pyhd8ed1ab_0        conda-forge
gevent                     25.5.1           py313ha7868ed_0     conda-forge
greenlet                   3.2.3            py313h5813708_0     conda-forge
idna                       3.10             pyhd8ed1ab_1        conda-forge
importlib-metadata         8.7.0            pyhe01879c_1        conda-forge
itsdangerous               2.2.0            pyhd8ed1ab_1        conda-forge
jinja2                     3.1.6            pyhd8ed1ab_0        conda-forge
libffi                     3.4.4            hd77b12b_1
libiconv                   1.18             h135ad9c_1          conda-forge
libmpdec                   4.0.0            h827c3e9_0
libxml2                    2.13.8           h866ff63_0
libxslt                    1.1.41           h0739af5_0
lxml                       5.3.0            py313h395c83e_1
markdown                   3.8.2            pyhd8ed1ab_0        conda-forge
markdown-it-py             3.0.0            pyhd8ed1ab_1        conda-forge
markupsafe                 3.0.2            py313hb4c8b1a_1     conda-forge
mdurl                      0.1.2            pyhd8ed1ab_1        conda-forge
openssl                    3.5.1            h725018a_0          conda-forge
ordered-set                4.1.0            pyhd8ed1ab_1        conda-forge
pelican                    4.11.0           pyhd8ed1ab_0        conda-forge
pip                        25.1             pyhc872135_2
pycparser                  2.22             pyh29332c3_1        conda-forge
pygments                   2.18.0           pyhd8ed1ab_1        conda-forge
python                     3.13.5           h286a616_100_cp313
python-dateutil            2.9.0.post0      pyhe01879c_2        conda-forge
python-tzdata              2025.2           pyhd8ed1ab_0        conda-forge
python_abi                 3.13             0_cp313
rich                       14.0.0           pyh29332c3_0        conda-forge
setuptools                 78.1.1           py313haa95532_0
six                        1.17.0           pyhd8ed1ab_0        conda-forge
sniffio                    1.3.1            pyhd8ed1ab_1        conda-forge
soupsieve                  2.7              pyhd8ed1ab_0        conda-forge
sqlite                     3.45.3           h2bbff1b_0
tk                         8.6.14           h5e9d12e_1
typing-extensions          4.14.1           h4440ef1_0          conda-forge
typing_extensions          4.14.1           pyhe01879c_0        conda-forge
tzdata                     2025b            h04d1e81_0
ucrt                       10.0.22621.0     haa95532_0
unidecode                  1.3.8            pyh29332c3_1        conda-forge
vc                         14.3             h2df5915_10
vc14_runtime               14.44.35208      h4927774_10
vs2015_runtime             14.44.35208      ha6b5a95_10
watchfiles                 1.1.0            py313hf3b5b86_0     conda-forge
werkzeug                   3.1.3            pyhd8ed1ab_1        conda-forge
wheel                      0.45.1           py313haa95532_0
xz                         5.6.4            h4754444_1
zipp                       3.23.0           pyhd8ed1ab_0        conda-forge
zlib                       1.2.13           h8cc25b3_1
zope.event                 5.1              pyhe01879c_0        conda-forge
zope.interface             7.2              py313ha7868ed_0     conda-forge

(cmsimde) Y:\tmp\cad2025>