from pydantic import BaseModel, ConfigDict

from analog_daddy.units import Length, Voltage, Width


class DefaultConfig(BaseModel):
    """
    Defaults used to describe the parameters used for sizing and sweeps.

    Examples
    --------
    >>> conf = DefaultConfig()
    >>> conf.min_length
    Length('45 nm')
    >>> conf.is_finfet
    False
    >>> conf.model_dump(context={"quantity_format": "str"})["min_width"]
    '90 nm'
    >>> conf.model_dump(context={"quantity_format": "str"})["is_finfet"]
    False
    """  # noqa: DOC601, DOC603

    model_config = ConfigDict(use_attribute_docstrings=True)

    vdd: Voltage = Voltage("900m")
    """Supply voltage."""

    is_finfet: bool = False
    """Technology permits integral multiples for length/width using stacking and multipliers."""

    min_length: Length = Length("45n")
    """The minimum length of your transistor."""

    max_length: Length = Length("10 um")
    """The maximum length of your transistor."""

    length_increment: Length = Length("10 nm")
    """The default increment of length (used only when ``is_finfet`` is False)."""

    min_width: Width = Width("90 nm")
    """The minimum width of single finger of your transistor."""

    max_width: Width = Width("1000 um")
    """The maximum width of a single finger of your transistor."""

    voltage_step: Voltage = Voltage("20 mV")
    """Defaults for voltage sweeps. Reducing step size won't improve accuracy."""
