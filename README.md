# İki Kaplumbağa Launch Dosyası

kt1 ve kt2 namespace'lerinde iki turtlesim açar, kaplumbağalar farklı parametrelerle daire çizer.

## Komutlar

    cd ~/ros2_ws
    colcon build --packages-select launch_py
    source install/setup.bash
    ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=3.0 hiz2:=1.5
    rqt_graph

hiz1 ve hiz2 komut satırından, donus_hizi config/kaplumbaga.yaml dosyasından okunur.
