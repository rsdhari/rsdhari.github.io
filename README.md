# Dr. RS Dhari

Academic profile and publications site built with the [Hugo Blox Academic CV starter](https://github.com/HugoBlox/hugo-theme-academic-cv) at commit `2fdd4c25960859723030d4f10939334b7133e1db`. The intended public address is `https://rsdhari.github.io/`.

## Preview locally

Use Hugo Extended 0.162.0, Go 1.23 or newer, Node.js 22, and pnpm 10.14.0. From the repository root, run:

```powershell
pnpm install --frozen-lockfile
pnpm build
python -m http.server 1313 --bind 127.0.0.1 --directory public
```

Open `http://127.0.0.1:1313/` on the computer running the server. This preview serves the production build and its Pagefind search index. Run `pnpm build` again to refresh both after editing.

## Edit the site

- Edit the author profile in `data/authors/me.yaml` and the research overview in `content/_index.md`.
- Each work has an `index.md` and `citation.bib` under `content/publications/`. Update `static/publications.bib` when adding or changing a citation.
- The 23 initial records were matched by DOI against [ORCID](https://orcid.org/0000-0001-7028-8546), Crossref or DataCite, and OpenAlex. The BibTeX records use the issue year when available. Works available online before assignment to a future issue are already listed. The Google Scholar links on each paper search by its title.

## Publish on GitHub Pages

1. In the `rsdhari` account, create an empty repository named `rsdhari.github.io`. Use a public repository on GitHub Free.
2. Under **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**.
3. From the local repository, run:

   ```powershell
   git remote add origin https://github.com/rsdhari/rsdhari.github.io.git
   git push -u origin main
   ```

4. Open the **Actions** tab and confirm the Pages deployment completed. If Pages was enabled after the first push, run **Deploy to GitHub Pages** manually from that tab.

[GitHub Pages publishing sources](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
