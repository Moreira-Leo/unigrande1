from tortoise import fields, models

class PeriodoLetivo(models.Model):
    id: int = fields.IntField(pk=True)
    ano: int = fields.IntField() # ano que pode ser 2023, 2024, etc
    semestre: int = fields.IntField() # semestre que pode ser 1 ou 2
    data_inicio: datetime = fields.DatetimeField() 
    data_fim: datetime = fields.DatetimeField()

    class Meta:
        table = "periodo_letivo"
        unique_together = ["-ano", "-semestre"]
        indexes = (("ano", "semestre"),)
        
class Professor (models.Model):
    