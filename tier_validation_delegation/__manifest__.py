{
    'name': 'Tier Validation Delegation',
    'version': '16.0.1.0.0',
    'summary': 'Add delegation user to Tier Validation Definitions',
    'author': 'DPS',
    'depends': ['base_tier_validation'], # Murni hanya bergantung pada base module OCA
    'data': [
        'views/tier_definition_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}
