from django import forms

from system.services import WarehouseService

class WarehouseSelectionForm(forms.Form):
    warehouse_select = forms.ChoiceField(
        label="Seleccione el almacén donde desea ingresar:",
        required=True,
        widget=forms.Select(attrs={'id': 'warehouse-select'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Cargar opciones dinámicamente cada vez
        service = WarehouseService()
        warehouses = service.getAllActive()
        
        # Convertir objetos Warehouse a tuplas (id, name)
        choices = [(w.id, w.name) for w in warehouses]
        self.fields['warehouse_select'].choices = choices

    def clean_warehouse_select(self):
        warehouse_id = self.cleaned_data.get('warehouse_select')
        service = WarehouseService()
        warehouse = service.getById(warehouse_id)
        
        if not warehouse or not warehouse.is_active:
            raise forms.ValidationError("Almacén no válido o inactivo.")
        return warehouse_id