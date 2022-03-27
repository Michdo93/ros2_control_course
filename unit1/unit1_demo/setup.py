
from glob import glob

from setuptools import setup

package_name = "unit1_demo"

setup(
    name=package_name,
    version="0.0.1",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages",
         ["resource/" + package_name]),
        ("share/" + package_name, ["package.xml"]),
        ("share/" + package_name, glob("launch/*.launch.py")),
        ("share/" + package_name + "/config", glob('config/*.yaml')),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    author="user",
    author_email="user@todo.todo",
    maintainer="user",
    maintainer_email="user@todo.todo",
    keywords=["ROS"],
    classifiers=[
        "Intended Audience :: Developers",
        "License :: OSI Approved :: Apache Software License",
        "Programming Language :: Python",
        "Topic :: Software Development",
    ],
    description="Demo nodes for unit 1 of the ros2_control framework course.",
    long_description="""\
Demo nodes for unit 1 of the ros2_control framework course.""",
    license="BSD-3-Clause",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "joint_position_publisher_node = \
                unit1_demo.joint_position_publisher_node:main",
            "joint_trajectory_publisher_node = \
                unit1_demo.joint_trajectory_publisher_node:main",
        ],
    },
)
