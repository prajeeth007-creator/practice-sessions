def climate_identifier(temperature, humidity, precipitation):
    """
    Identifies climate type based on environmental parameters.
    
    Args:
        temperature: Average temperature in Celsius
        humidity: Humidity percentage (0-100)
        precipitation: Annual precipitation in mm
    
    Returns:
        str: Climate classification
    """
    if temperature > 20 and humidity > 60 and precipitation > 2000:
        return "Tropical"
    elif temperature > 18 and precipitation < 250:
        return "Desert"
    elif temperature < 0 and precipitation > 500:
        return "Polar"
    elif 10 <= temperature <= 20 and precipitation > 500:
        return "Temperate"
    else:
        return "Unknown"


# Example usage
if __name__ == "__main__":
    climate = climate_identifier(25, 75, 2500)
    print(f"Identified Climate: {climate}")