module.exports = {
  extends: ["@commitlint/config-conventional"],
  // Dependabot writes "chore(deps): Bump ..." (capital B), which the
  // subject-case rule rejects. Bot commits are exempt.
  ignores: [(message) => /^chore\(deps(-dev)?\): Bump /.test(message) || /^chore\(deps(-dev)?\): Update /.test(message)],
};
