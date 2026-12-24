# SPDX-FileCopyrightText: 2026 Kaoru031
# SPDX-License-Identifier: BSD-3-Clause

import os
from glob import glob
from setuptools import find_packages, setup

package_name = 'unit_converter'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Kaoru031',
    maintainer_email='s25c1035lt@chibatech.ac.jp',
    description='Convert temperature from Celsius to Fahrenheit and Kelvin.',
    license='BSD-3-Clause',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'converter = unit_converter.converter:main',
        ],
    },
)
