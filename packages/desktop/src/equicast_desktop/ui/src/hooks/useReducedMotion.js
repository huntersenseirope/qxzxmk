// 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
import { useMediaQuery } from './useMediaQuery.js';

/** True while the person has asked their system for less motion. */
export function useReducedMotion() {
  return useMediaQuery('(prefers-reduced-motion: reduce)');
}
