# The COPYRIGHT file at the top level of this repository contains the full
# copyright notices and license terms.
from trytond.model import ModelSQL, ModelView, fields
from trytond.pyson import Eval
from trytond.pool import PoolMeta

__all__ = ['Party', 'PartyAlternativeReport']


class PartyAlternativeReport(ModelSQL, ModelView):
    '''Party Alternative Report'''
    __name__ = 'party.alternative_report'

    party = fields.Many2One('party.party', 'Party', required=True,
        ondelete='CASCADE')
    model_name = fields.Selection([], 'Model', required=True)
    report = fields.Many2One('ir.action.report', 'Report', required=True,
        ondelete='CASCADE', domain=[
            ('model', '=', Eval('model_name')),
            ])

    def get_rec_name(self, name):
        parts = []
        if self.party:
            parts.append(self.party.rec_name)
        if self.report:
            parts.append(self.report.rec_name)
        return ' — '.join(parts) or super().get_rec_name(name)

    @classmethod
    def search_rec_name(cls, name, clause):
        operator = 'AND' if clause[1].startswith(('!', 'not ')) else 'OR'
        return [operator,
            ('party.rec_name', *clause[1:]),
            ('report.rec_name', *clause[1:]),
            ]


class Party(metaclass=PoolMeta):
    __name__ = 'party.party'

    alternative_reports = fields.One2Many('party.alternative_report', 'party',
        'Alternative Reports')
