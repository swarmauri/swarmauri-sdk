from swarmauri_archive_elite import EliteArchive
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from swarmauri_base.fitness.selection import ArchiveUpdate, Snapshot

row = Scored("a", Fitness((Objective("quality", "units"),), (1,)))
print(EliteArchive().update(ArchiveUpdate(Snapshot(), (row,))).members[0].id)
