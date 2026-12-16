"""In-memory, single-listing reference for the stated domain rules."""
from dataclasses import dataclass, field
import re

from baseline import CONDITION_MAX, CONDITION_MIN, PRICE_MAX, PRICE_MIN


def price_paise(raw):
    """Return a result code and, on acceptance, an integer paise value."""
    if raw is None or raw == '':
        return 'missing', None
    if not isinstance(raw, str) or not re.fullmatch(r'-?[0-9]+(?:\.[0-9]+)?', raw):
        return 'malformed', None
    whole, _, digits = raw.partition('.')
    if len(digits) > 2:
        return 'precision', None
    unsigned_whole = whole.lstrip('-').lstrip('0') or '0'
    if len(unsigned_whole) > len(str(PRICE_MAX // 100)):
        return ('below' if whole.startswith('-') else 'above'), None
    absolute_paise = int(unsigned_whole) * 100 + int(digits.ljust(2, '0'))
    paise = -absolute_paise if whole.startswith('-') else absolute_paise
    if paise < PRICE_MIN:
        return 'below', None
    if paise > PRICE_MAX:
        return 'above', None
    return 'ok', paise


def valid_condition(value):
    return type(value) is int and CONDITION_MIN <= value <= CONDITION_MAX


def valid_fields(fields):
    for name, limit in [('title', 120), ('author', 100), ('edition', 40)]:
        text = fields.get(name)
        if not isinstance(text, str) or not 1 <= len(text.strip()) <= limit:
            return False
    isbn = fields.get('isbn')
    return isbn is None or (isinstance(isbn, str) and bool(re.fullmatch(r'[0-9]{10}|[0-9]{13}', isbn)))


def moderation_rule(authorized, pending, prohibited, action, reason):
    if not authorized:
        return 'forbidden'
    if not pending:
        return 'wrong_state'
    if action not in ('approve', 'reject'):
        return 'invalid_action'
    if prohibited and action == 'approve':
        return 'prohibited'
    if action == 'approve':
        return 'approve'
    if not isinstance(reason, str) or not reason.strip():
        return 'reason_required'
    return 'reject'


@dataclass
class Listing:
    owner: str
    verified: set
    state: str = 'Draft'
    audit: list = field(default_factory=list)
    buyer: str | None = None
    plan_at: int | None = None
    confirmed: set = field(default_factory=set)
    reservation_number: int = 0
    exchange_id: str | None = None

    def _owner(self, person):
        return person == self.owner and person in self.verified

    def submit(self, person, fields, price, condition):
        if not self._owner(person):
            return 'forbidden'
        if self.state != 'Draft':
            return 'wrong_state'
        if not valid_fields(fields) or price_paise(price)[0] != 'ok' or not valid_condition(condition):
            return 'invalid_fields'
        self.state = 'PendingReview'
        return 'submitted'

    def moderate(self, moderator_id, authorized, prohibited, action, reason=None):
        decision = moderation_rule(authorized, self.state == 'PendingReview', prohibited, action, reason)
        if decision in ('approve', 'reject'):
            self.state = 'Active' if decision == 'approve' else 'Rejected'
            self.audit.append((moderator_id, 'PendingReview', self.state,
                               reason.strip() if decision == 'reject' else None))
        return decision

    def edit(self, person):
        if not self._owner(person):
            return 'forbidden'
        if self.state not in ('Draft', 'Rejected', 'Active'):
            return 'wrong_state'
        self.state = 'Draft'
        return 'edited'

    def withdraw(self, person):
        if not self._owner(person):
            return 'forbidden'
        if self.state not in ('Draft', 'PendingReview', 'Rejected', 'Active'):
            return 'wrong_state'
        self.state = 'Withdrawn'
        return 'withdrawn'

    def reserve(self, person):
        if person == self.owner or person not in self.verified:
            return 'forbidden'
        if self.state != 'Active':
            return 'conflict'
        self.reservation_number += 1
        self.buyer = person
        self.state = 'Reserved'
        return 'reserved'

    def set_accepted_plan(self, at):
        """Inject a mutually accepted campus plan supplied by the product boundary."""
        if self.state != 'Reserved':
            raise ValueError('accepted plan requires a live reservation')
        self.plan_at = at

    def _participant(self, person):
        return person in self.verified and person in (self.owner, self.buyer)

    def cancel(self, person):
        if not self._participant(person):
            return 'forbidden'
        if self.state != 'Reserved':
            return 'wrong_state'
        self.state = 'Active'
        self.buyer = None
        self.plan_at = None
        self.confirmed.clear()
        return 'canceled'

    def confirm(self, person, now):
        if not self._participant(person):
            return 'forbidden'
        if self.state == 'Sold':
            return 'duplicate'
        if self.state != 'Reserved' or self.plan_at is None or now < self.plan_at:
            return 'not_ready'
        if person in self.confirmed:
            return 'duplicate'
        self.confirmed.add(person)
        if len(self.confirmed) == 1:
            return 'waiting'
        self.state = 'Sold'
        self.exchange_id = f'exchange-{self.reservation_number}'
        return 'complete'
