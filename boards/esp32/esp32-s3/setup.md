# Setup

## 1. What you need

- A Micro-USB **data** cable (charge-only cables will not program the board)

## 2. Install the toolchain

Follow the [ESP-IDF get started guide](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/get-started/index.html) and choose your chip.

## 3. First run

In a terminal with the ESP-IDF environment activated:

```bash
mkdir -p ~/esp && cd ~/esp
cp -r $IDF_PATH/examples/get-started/hello_world .
cd hello_world
idf.py set-target esp32s3
idf.py build
idf.py -p PORT flash monitor
```

Replace `PORT` with the serial port (`/dev/cu.*` on macOS, `/dev/tty*` on Linux). Exit the monitor with `Ctrl+]`.

## 4. Troubleshooting

If flashing fails, hold **Boot**, press **Reset** (labelled EN on some boards), then release to enter download mode.
