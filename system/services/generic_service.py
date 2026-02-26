from typing import TypeVar, Generic, List, Type, Any, Optional
from abc import ABC
from django.db import models

# Al poner bound=models.Model, le estás diciendo a Python:
# "Cualquier clase que use este servicio debe ser una subclase de models.Model de Django".
T = TypeVar('T', bound=models.Model)

class GenericService(ABC, Generic[T]):
    """
    Esta es una 'Interface' y 'GenericServiceImpl' combinadas.
    """
    model: Type[T]

    def getAll(self) -> List[T]:
        return list(self.model.objects.all())

    def getById(self, id: Any) -> Optional[T]:
        return self.model.objects.filter(pk=id).first()

    def create(self, data: dict) -> T:
        instance = self.model(**data)
        instance.save()
        return instance

    def update(self, id: Any, data: dict) -> T:
        instance = self.model.objects.get(pk=id)
        for key, value in data.items():
            setattr(instance, key, value)
        instance.save()
        return instance

    # def delete(self, id: Any) -> None:
    #     self.model.objects.filter(pk=id).delete()