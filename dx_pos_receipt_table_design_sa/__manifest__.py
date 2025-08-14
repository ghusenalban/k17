# -*- coding: utf-8 -*-
{
    'name': "POS Receipt Table Design For Saudi Simple Electronic Invoice",

    'summary': """
        Change default pos receipt design to table design For Saudi Simple Electronic Invoice.""",

    'description': """
        Change default pos receipt design to table design to be more readable and easy to get quantities and price,
    """,

    'author': "SADEEM",
    'website': "https://sadeem.cloud",

    'category': 'Point of Sale',
    'version': '17.231127',

    'depends': ['l10n_sa_pos'],
    'assets': {
        'point_of_sale._assets_pos': [
            'dx_pos_receipt_table_design_sa/static/src/xml/OrderReceipt.xml',
        ],
    },
    'images': ['static/description/images/banner.gif'],
    'price': 0.00,
    'currency': 'USD',
    'installable': True,
    'auto_install': False,
    'license': 'OPL-1',
}
