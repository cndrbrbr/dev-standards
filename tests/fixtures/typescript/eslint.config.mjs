import parser from "@typescript-eslint/parser";
export default [{ignores:["dist/**"]},{files:["**/*.ts"],languageOptions:{parser,ecmaVersion:"latest",sourceType:"module"},rules:{"no-debugger":"error","no-eval":"error"}}];
