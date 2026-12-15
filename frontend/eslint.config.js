import tseslint from "typescript-eslint";

export default tseslint.config(
  { ignores: ["src/client/**"] },
  tseslint.configs.recommended,
);
