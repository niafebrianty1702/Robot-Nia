# Robot-Nia

Monorepo proyek robot (praktikum rekayasa perangkat lunak robotika).

## Struktur
- `hardware/` skematik, BOM, tautan CAD
- `firmware/` kode low level
- `ros2_ws/src/` paket ROS2 (description, control, navigation, perception)
- `docker/` lingkungan build reproducible
- `docs/` arsitektur, ADR, panduan
- `.github/workflows/` pipeline CI/CD

## Menjalankan test
    cd ros2_ws/src/robot_control
    PYTHONPATH=. pytest -v
