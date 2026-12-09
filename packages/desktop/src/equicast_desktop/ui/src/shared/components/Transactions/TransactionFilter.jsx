// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
const OPTIONS = [
  ['', 'All'],
  ['BUY', 'Buy'],
  ['SELL', 'Sell'],
];

/**
 * Chooses which trades the table lists: all, buys or sells.
 * @param {{ side: string, onChange: (side: string) => void }} props
 */
export function TransactionFilter({ side, onChange }) {
  return (
    <div className="transaction-filter" role="group" aria-label="Filter transactions by type">
      {OPTIONS.map(([value, label]) => (
        <button
          key={value}
          type="button"
          aria-pressed={side === value}
          onClick={() => onChange(value)}
        >
          {label}
        </button>
      ))}
    </div>
  );
}
