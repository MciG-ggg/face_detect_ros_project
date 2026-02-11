from setuptools import find_packages, setup

package_name = 'face_detect_service'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/resource', ['resource/default.png']),
        ('share/' + package_name + '/resource', ['resource/test.png']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mcig',
    maintainer_email='mcigggg399026@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'demo_face_detect = face_detect_service.demo_face_detect:main',
            'face_detect_server = face_detect_service.face_detect_server:main',
            'face_detect_client = face_detect_service.face_detect_client:main',
        ],
    },
)
