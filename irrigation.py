def irrigation_status(moisture):
    if moisture < 30:
        return "Pump ON"
    return "Pump OFF"
