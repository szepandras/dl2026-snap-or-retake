## Reproducing the Selected Submission (`resnet50`)

### Trained Checkpoints
Download the four fold checkpoints and place them under `models/resnet50/`:

- folder: https://bmeedu-my.sharepoint.com/:f:/r/personal/szepandras_edu_bme_hu/_layouts/15/onedrive.aspx?id=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50&share=cgrwabfro0AYQ4W%2D0jsIDtkFEgUDrjsyPcS%2DiUU2sY1fyxDAgA

- `resnet50_768_fold0_seed42.pt`: https://bmeedu-my.sharepoint.com/:u:/r/personal/szepandras_edu_bme_hu/_layouts/15/onedrive.aspx?id=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50%2Fresnet50%5F768%5Ffold0%5Fseed42%2Ept&parent=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50&share=cQowWuwNTQY6SrMeVuh3aSa6EgUDQJPB%5Fk%5FpF4AUttGwWl8fsQ | Size: `~90 MB` | SHA-256: `C7F4A84402A3D020E88B686A91EAA8478DC0D9A255B8D3A9C6E3CE84539A877E`
- `resnet50_768_fold1_seed42.pt`: https://bmeedu-my.sharepoint.com/:u:/r/personal/szepandras_edu_bme_hu/_layouts/15/onedrive.aspx?id=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50%2Fresnet50%5F768%5Ffold1%5Fseed42%2Ept&parent=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50&share=cQpSPIYW6YrmTJgNvORPOHaLEgUDd98JWUS1Nl%2D5xetvrN9Ebw | Size: `~90 MB` | SHA-256: `9C740F019AEF728D3CD4D47D799CF9E8337B32D199B290A14C3B2DF1DEE3A384`
- `resnet50_768_fold2_seed42.pt`: https://bmeedu-my.sharepoint.com/:u:/r/personal/szepandras_edu_bme_hu/_layouts/15/onedrive.aspx?id=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50%2Fresnet50%5F768%5Ffold2%5Fseed42%2Ept&parent=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50&share=cQrtHpNewtsESoifh5FV5YpnEgUDaikQd6%2DcATmE5hPeWMCY0g | Size: `~90 MB` | SHA-256: `F526D143AD43C06B17877C37C24B36A299A1E1F53D076B046EE8054B55D04CAC`
- `resnet50_768_fold3_seed42.pt`: https://bmeedu-my.sharepoint.com/:u:/r/personal/szepandras_edu_bme_hu/_layouts/15/onedrive.aspx?id=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50%2Fresnet50%5F768%5Ffold3%5Fseed42%2Ept&parent=%2Fpersonal%2Fszepandras%5Fedu%5Fbme%5Fhu%2FDocuments%2Fdl2026%2Fresnet50&share=cQqkTALgic%2DdRIyjRcmm0WisEgUDvducT%5FtjaVLkjqQ0gkYu1g | Size: `~90 MB` | SHA-256: `EACA23CDB90BAB3FE2B0FD3D9BBDB46826B9248BC40F0BBEC0DBCB21F71E74D5`

### Rebuild Submission
```bash
docker compose run --rm dev bash -c 'python -u -m src.predict models/resnet50/*_fold?_*.pt --batch-size 8 --workers 2 --out submissions/resnet50.csv'