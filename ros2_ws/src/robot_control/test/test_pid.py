import pytest
from robot_control.pid import PID


def test_proportional_only():
    pid = PID(kp=2.0, ki=0.0, kd=0.0)
    assert pid.update(setpoint=10.0, measurement=4.0, dt=0.1) == pytest.approx(12.0)


def test_zero_error_gives_zero_output():
    pid = PID(kp=1.0, ki=1.0, kd=1.0)
    assert pid.update(5.0, 5.0, 0.1) == pytest.approx(0.0)


def test_integral_accumulates():
    pid = PID(kp=0.0, ki=1.0, kd=0.0)
    pid.update(1.0, 0.0, 1.0)
    out = pid.update(1.0, 0.0, 1.0)
    assert out == pytest.approx(2.0)


def test_reset_clears_state():
    pid = PID(kp=0.0, ki=1.0, kd=0.0)
    pid.update(1.0, 0.0, 1.0)
    pid.reset()
    assert pid.integral == 0.0


def test_anti_windup_clamps_integral():
    pid = PID(kp=0.0, ki=1.0, kd=0.0, integral_limit=2.0)
    for _ in range(100):
        pid.update(10.0, 0.0, 1.0)
    assert pid.integral == pytest.approx(2.0)


def test_no_limit_integral_grows():
    pid = PID(kp=0.0, ki=1.0, kd=0.0)
    for _ in range(10):
        pid.update(1.0, 0.0, 1.0)
    assert pid.integral == pytest.approx(10.0)
