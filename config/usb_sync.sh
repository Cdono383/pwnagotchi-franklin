#!/bin/bash

LABEL="FRANKLIN"
MOUNT_POINT="/mnt/franklin_usb"
HANDSHAKES="/home/pi/handshakes"
PROBES="/home/pi/probes"

# Find the device with label FRANKLIN
DEVICE=$(blkid -L "$LABEL" 2>/dev/null)

if [ -z "$DEVICE" ]; then
    echo "USB stick not found"
    exit 1
fi

# Mount if not already mounted
mkdir -p "$MOUNT_POINT"
if ! mountpoint -q "$MOUNT_POINT"; then
    mount "$DEVICE" "$MOUNT_POINT"
fi

# Sync handshakes
if [ -d "$HANDSHAKES" ]; then
    rsync -av "$HANDSHAKES/" "$MOUNT_POINT/handshakes/"
fi

# Sync probes
if [ -d "$PROBES" ]; then
    rsync -av "$PROBES/" "$MOUNT_POINT/probes/"
fi

# Flush writes
sync

echo "Sync complete"
