import b from './vitest.config'; export default { ...b, test: { ...(b as any).test, setupFiles: ['./test/zz-trace.setup.ts'] } };
