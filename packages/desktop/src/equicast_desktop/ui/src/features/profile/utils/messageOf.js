// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
/**
 * The text to show for a failed request.
 * @param {unknown} err
 * @returns {string}
 */
export const messageOf = (err) => (err instanceof Error ? err.message : String(err));
