from pathlib import Path

import yaml


def main():
    repo_root = Path(__file__).resolve().parents[1]
    config_file = repo_root / "config" / "quad.yaml"
    config = yaml.safe_load(config_file.read_text(encoding="utf-8"))

    vehicle = config["vehicle"]
    mass = float(vehicle["mass_kg"])
    rotor_count = int(vehicle["rotor_count"])
    gravity = float(config["gravity_m_s2"])

    if mass <= 0 or rotor_count <= 0 or gravity <= 0:
        raise ValueError("Mass, rotor count and gravity must be positive.")

    weight = mass * gravity
    thrust_per_rotor = weight / rotor_count
    print(f"Vehicle: {vehicle['name']}")
    print(f"Mass: {mass:.3f} kg")
    print(f"Total weight: {weight:.3f} N")
    print(f"Static thrust per rotor: {thrust_per_rotor:.3f} N")


if __name__ == "__main__":
    main()
