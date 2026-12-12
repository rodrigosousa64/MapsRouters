import re


def separar_coordenadas(coordenadas: str) -> dict[str, float]:
    """
    Recebe uma string de coordenadas (ex: "-23.550520, -46.633308" ou "-23.550520 -46.633308")
    e retorna um dicionário com latitude e longitude como float.
    """
    if not coordenadas or not str(coordenadas).strip():
        raise ValueError("As coordenadas não podem estar vazias.")

    # Aceita separadores como vírgula, ponto-e-vírgula ou espaço(s)
    partes = [p.strip() for p in re.split(r"[,;\s]+", str(coordenadas).strip()) if p.strip()]

    if len(partes) != 2:
        raise ValueError(
            "Formato inválido. Informe latitude e longitude (ex: '-23.550520, -46.633308')."
        )

    try:
        latitude = float(partes[0])
        longitude = float(partes[1])
    except ValueError as exc:
        raise ValueError("Latitude e longitude devem ser números válidos.") from exc

    if not (-90 <= latitude <= 90):
        raise ValueError(f"Latitude fora do intervalo válido (-90 a 90): {latitude}")

    if not (-180 <= longitude <= 180):
        raise ValueError(f"Longitude fora do intervalo válido (-180 a 180): {longitude}")

    return {
        "latitude": latitude,
        "longitude": longitude,
    }
