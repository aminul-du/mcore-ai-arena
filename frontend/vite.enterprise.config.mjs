import {defineConfig} from "vite";
export default defineConfig({
  base:"/enterprise/",
  publicDir:false,
  build:{rollupOptions:{input:"enterprise.html"}}
});
