#!/bin/bash
IMG="/home/pizero/scalegate/assets/$1.png"

if [ ! -f "$IMG" ]; then
    echo "Uso: ./show.sh [pare|siga]"
    exit 1
fi

sudo pkill -f "fim -T 1"
sudo fim -T 1 -a -q "$IMG" >/dev/null 2>&1 &
