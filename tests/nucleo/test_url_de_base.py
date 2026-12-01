"""La URL de la base se traduce bien, incluida la de Neon con TLS obligatorio."""

from config.settings import _base_de_datos


def test_url_de_neon_conserva_sslmode_y_channel_binding():
    url = "postgresql://dueno:cla%40ve@ep-ejemplo.us-east-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
    base = _base_de_datos(url)
    assert (base["HOST"], base["PORT"], base["NAME"], base["PASSWORD"]) == (
        "ep-ejemplo.us-east-2.aws.neon.tech",
        "5432",
        "neondb",
        "cla@ve",
    )
    assert base["OPTIONS"] == {
        "connect_timeout": 10,
        "sslmode": "require",
        "channel_binding": "require",
    }


def test_url_sin_consulta_queda_como_antes():
    base = _base_de_datos("postgresql://fitmanage@localhost:5433/fitmanage")
    assert base["OPTIONS"] == {"connect_timeout": 10}


def test_otras_opciones_de_la_url_no_pasan_a_la_conexion():
    base = _base_de_datos("postgresql://u:c@h/b?sslmode=require&application_name=x")
    assert base["OPTIONS"] == {"connect_timeout": 10, "sslmode": "require"}
