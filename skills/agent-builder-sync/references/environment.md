# Environment — compatibility route for external service access

The Environment capability is now part of [Operations](operations.md). Keep
this reference and existing `environment.md` workspace records/locators
usable for established agents. New workspaces use Operations as the canonical
resource; do not initialize a second Environment record.

After Agent Builder Sync root, read operations.md for setup, check, repair or sync
environment and follow its access-operation and legacy compatibility sections.
An existing configured Environment record remains the authority for its claims;
maintain it in place when authorized, preserve approved access methods and
restrictions, and link from Operations rather than duplicate. Missing access
does not mean the resource should be removed. An inaccessible configured
record is a gap, not a reason to invent a new one. No automatic migration;
use migration.md for a scoped human-approved transition.

For existing guidance needing a minimal compatible cue, root owns the single
managed block and preserves independent legacy sections:

    Environment: [confirmed environment record]
    Before work that benefits from external service access, consult relevant
    entries and discover/use the available authorized access method.
    Verify actual access and intended target; expected access grants no
    new permissions. Diagnose/restore within existing authority or report
    the specific blocker. Ordinary use needs no Agent Builder.
    Load Agent Builder Sync + operations.md for requested setup/check/repair/sync
    environment; never persist credentials or perform unrelated setup.

No new permission, connection audit, credential transfer, installation or
workspace migration is implied. System Operations owns ordinary investigation,
including necessary in-scope access restoration; persistent maintenance is
explicit. The Operations reference retains the detailed setup/check/repair
contract and verification safeguards.
