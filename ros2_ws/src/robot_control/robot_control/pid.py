"""Kontroler PID sederhana dengan anti-windup (integral clamping)."""
from typing import Optional


class PID:
    def __init__(self, kp: float, ki: float, kd: float,
                 integral_limit: Optional[float] = None):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.integral_limit = integral_limit
        self.integral = 0.0
        self.prev_error = 0.0

    def reset(self) -> None:
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint: float, measurement: float, dt: float) -> float:
        error = setpoint - measurement
        self.integral += error * dt

        # anti-windup: batasi nilai integral
        if self.integral_limit is not None:
            self.integral = max(-self.integral_limit,
                                min(self.integral_limit, self.integral))

        derivative = (error - self.prev_error) / dt if dt > 0 else 0.0
        self.prev_error = error
        return self.kp * error + self.ki * self.integral + self.kd * derivative
