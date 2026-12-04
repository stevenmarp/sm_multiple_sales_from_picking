from odoo import api, fields, models, _
from odoo.exceptions import AccessError, UserError


def open_orders(orders):
    orders.check_access("read")
    values = {"type": "ir.actions.act_window", "name": _("Generated Quotations"), "res_model": orders._name, "view_mode": "list,form", "domain": [("id", "in", orders.ids)]}
    if len(orders) == 1:
        values.update(view_mode="form", res_id=orders.id, views=[(False, "form")])
    return values



class StockPicking(models.Model):
    _inherit = "stock.picking"

    def action_sm_create_sales_per_transfer(self):
        return self.action_sm_create_sale_from_transfer()
