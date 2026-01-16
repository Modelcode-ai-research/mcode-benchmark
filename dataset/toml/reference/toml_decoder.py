#!/usr/bin/env python3
"""
TOML decoder for toml-test compatibility.

Reads TOML from stdin, outputs tagged JSON to stdout.
Exit code 0 on success, non-zero on error.
"""
import sys
import json
from datetime import datetime, date, time

# Add src to path so we can import tomli
sys.path.insert(0, 'src')
import tomli


def add_tags(obj):
    """Convert Python objects to toml-test tagged JSON format."""
    if isinstance(obj, dict):
        return {k: add_tags(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [add_tags(v) for v in obj]
    elif isinstance(obj, str):
        return {"type": "string", "value": obj}
    elif isinstance(obj, bool):
        return {"type": "bool", "value": str(obj).lower()}
    elif isinstance(obj, int):
        return {"type": "integer", "value": str(obj)}
    elif isinstance(obj, float):
        # Handle special float values
        if obj != obj:  # NaN
            return {"type": "float", "value": "nan"}
        elif obj == float("inf"):
            return {"type": "float", "value": "inf"}
        elif obj == float("-inf"):
            return {"type": "float", "value": "-inf"}
        # Format float to match toml-test expected format
        # Integer-like floats should not have decimal point: 1.0 -> "1"
        # But only for small numbers - large numbers keep repr() form
        import math
        if obj == 0.0 and math.copysign(1.0, obj) == -1.0:
            return {"type": "float", "value": "-0"}

        # Use repr() first to get Python's default formatting
        repr_val = repr(obj)

        # If repr() uses scientific notation, keep it as-is
        if 'e' in repr_val or 'E' in repr_val:
            return {"type": "float", "value": repr_val}

        # For decimal form, convert integer-like floats to integer string
        if obj == int(obj) and abs(obj) < 1e15:
            return {"type": "float", "value": str(int(obj))}

        # Otherwise use repr() value
        return {"type": "float", "value": repr_val}
    elif isinstance(obj, datetime):
        value = obj.isoformat()
        # Strip trailing zeros from fractional seconds
        # The timezone part (if any) comes after the fractional seconds
        if obj.tzinfo is not None:
            # Offset datetime - need to handle timezone suffix
            # Format: YYYY-MM-DDTHH:MM:SS.ffffff+HH:MM or YYYY-MM-DDTHH:MM:SS+HH:MM
            # Find the timezone part (starts with + or - after the time)
            tz_idx = max(value.rfind('+'), value.rfind('-'))
            if tz_idx > 10:  # Make sure it's the timezone, not the date separator
                time_part = value[:tz_idx]
                tz_part = value[tz_idx:]
                # Strip trailing zeros from fractional seconds in time part
                if '.' in time_part:
                    time_part = time_part.rstrip('0').rstrip('.')
                value = time_part + tz_part
            # Replace +00:00 with Z for UTC
            if value.endswith("+00:00"):
                value = value[:-6] + "Z"
            return {"type": "datetime", "value": value}
        else:
            # Local datetime (no timezone)
            # Strip trailing zeros from fractional seconds
            if '.' in value:
                value = value.rstrip('0').rstrip('.')
            return {"type": "datetime-local", "value": value}
    elif isinstance(obj, date):
        return {"type": "date-local", "value": obj.isoformat()}
    elif isinstance(obj, time):
        # Format time, stripping trailing zeros from fractional seconds
        value = obj.isoformat()
        # If there's a fractional part, strip trailing zeros
        if '.' in value:
            value = value.rstrip('0')
            # If we stripped all fractional digits, remove the decimal point too
            if value.endswith('.'):
                value = value[:-1]
        return {"type": "time-local", "value": value}
    else:
        raise TypeError(f"Unknown type: {type(obj)}")


def main():
    try:
        toml_data = sys.stdin.read()
        parsed = tomli.loads(toml_data)
        tagged = add_tags(parsed)
        json.dump(tagged, sys.stdout, indent=2)
        print()  # Trailing newline
        sys.exit(0)
    except tomli.TOMLDecodeError as e:
        print(f"TOML decode error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
