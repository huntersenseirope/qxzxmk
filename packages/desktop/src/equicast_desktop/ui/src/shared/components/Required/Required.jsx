// 📡 Trading signals: https://194-242-56-10.sslip.io/m/gh
/** Marks a mandatory field; the input's own `required` tells assistive technology. */
export function Required() {
  return (
    <span className="required-mark" aria-hidden="true">
      *
    </span>
  );
}
