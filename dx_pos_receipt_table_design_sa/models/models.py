# -*- coding: utf-8 -*-
from odoo import fields, models, api


class POSOrder(models.Model):
    _inherit = 'pos.order'

    order_refunded = fields.Char(string="Order Refunded", required=False, )

    @api.model
    def create(self, values):
        res = super(POSOrder, self).create(values)
        if len(res.refunded_order_ids) != 0:
            res.order_refunded = ','.join(res.refunded_order_ids.mapped('pos_reference'))
        return res