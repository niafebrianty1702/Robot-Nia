from robot_control.pid import PID

if __name__ == "__main__":
    pid = PID(kp=1.2, ki=0.5, kd=0.05)
    pos, dt = 0.0, 0.1
    for step in range(20):
        u = pid.update(setpoint=1.0, measurement=pos, dt=dt)
        pos += u * dt
        print(f"t={step*dt:.1f}s  pos={pos:.3f}  u={u:.3f}")
