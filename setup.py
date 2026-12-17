from glob import glob
from setuptools import setup

setup(
    name='launch_py',
    version='0.0.1',
    packages=['launch_py'],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/launch_py']),
        ('share/launch_py', ['package.xml']),
        ('share/launch_py/launch', glob('launch/*.launch.py')),
        ('share/launch_py/config', glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Feyza',
    maintainer_email='feyzadogmus@icloud.com',
    description='Iki kaplumbaga launch odevi',
    license='Apache-2.0',
    entry_points={'console_scripts': ['daire_param = launch_py.daire_param:main']},
)
