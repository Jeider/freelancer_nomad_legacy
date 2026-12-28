"""Regenerate the two trade conversations without rebuilding the universe."""
from pathlib import Path

from managers import courier_owners, trade_brokers
from tools.data_folder import DataFolder


def main():
    project = Path(__file__).resolve().parents[1]
    folder = DataFolder(root=project.parent.parent)
    bases = trade_brokers.configured_freeports(folder)
    report = courier_owners.refresh(project, folder, project / 'results/courier_owners', voice_group='rm0216')
    trade_brokers.generate(project, folder, bases)
    print('Traders:', report['owners'])
    print('Freeport brokers:', len(bases))


if __name__ == '__main__':
    main()
