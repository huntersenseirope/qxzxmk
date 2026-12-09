// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { SummaryStrip } from '../../../../shared/components/SummaryStrip/SummaryStrip.jsx';
import { holdingSummary } from './holdingSummary.js';

/**
 * The value, cost, shares, average price, profit or loss and income of a holding in one account.
 *
 * @param {object} props
 * @param {import('../OwnedShares/ownedShares.js').HoldingAccount} props.holding
 * @param {string} [props.currency] The user's currency.
 * @param {boolean} [props.balancesHidden]
 */
export function HoldingSummary({ holding, currency = 'GBP', balancesHidden = false }) {
  return <SummaryStrip compact items={holdingSummary(holding, currency, balancesHidden)} />;
}
