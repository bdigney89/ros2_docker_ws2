docker run -it --rm \
    --privileged \
    --network host \
    --ipc=host \
    --device=/dev/serial/by-id/usb-Basicmicro_Inc._USB_Roboclaw_2x15A-if00 \
    --name "$CONTAINER_NAME" \
    -v /dev:/dev \
    -v /run/udev:/run/udev:ro \
    -v ~/docker_control/humble/fromOld/ros2_docker_ws2:/ros2_docker_ws2 \
    ros2_rpi_control \
    
