# INPUT_MANIFEST · 外部资料只列路径/条数/SHA，不贴原文

禁止把 templates/ 或任何历史报告中的数字、as_of、倍率当本轮事实。

## 冻结口径
- 条数：8
- `BRIEF.md`  sha256 `977ca482eac5e2b610c260acf2bee4ad1f1588f88ca23b85dbdca80cac98b8cd`  bytes 5396
- `PROMPT.md`  sha256 `31beb870b9efc3886400cac43da935ff6b49fd2dc0a34d028115c06d64c6f5a1`  bytes 3882
- `SCOPE.md`  sha256 `cc64d172ae452ec6908216066128df804af0366796a1e8ac24c4843810a45c13`  bytes 1741
- `rules/AGENTS.md`  sha256 `62a20e2fb0109303223de45dca7b905c019bdee96cb6f3757e47e9ca1a3e3acd`  bytes 27295
- `rules/TRIAL_20261118.md`  sha256 `aaf4cd66fe44e664c3ca55658004a2a798a09aafe6629cac17ff2c37610b60e7`  bytes 7476
- `rules/analysis_rules_from_history.md`  sha256 `3535f8f4c9681f2a36eb851c596855abf08f50b3a154567bdc001d2f693161ad`  bytes 14927
- `rules/数据分析_theory_checklist.md`  sha256 `16cd3375bb1b0d3df223c8e33fb90293c72075183a4e70b448eb7f9a2c0097b9`  bytes 5691
- `runner.py`  sha256 `f0afc4c09256270b03c9ddedfe1d5eeabda49106d2bb7f6a9f75f7bbef0520c6`  bytes 15305

## SQL 模板（仅查询形状）round1
- 条数：10
- `templates/round1/00_schema_limit0.sql`  sha256 `35af4e91a09e7bd533d505e1d02dd25d0614299769c3774147e64f1b011ef393`  bytes 69
- `templates/round1/01_overall.sql`  sha256 `08a9026617cbc0553159884d045007501d971195a9c3663eef7bc05d38b78e4f`  bytes 1537
- `templates/round1/02_recent_d3d7.sql`  sha256 `3355c1f2cfa0138b3a4063e563a5d605ab857363529ec54a1bd7621868d1baf2`  bytes 1331
- `templates/round1/03_recent_d7_mature.sql`  sha256 `eddd871341710edbb131453efc2c1e4b52ee416774d7e08d2bf179d829d31e42`  bytes 1035
- `templates/round1/04_source_group_d30.sql`  sha256 `48ba54cd5886ae715238d4c245c6883ec496b947fe0b20e914c52afa668d2b8f`  bytes 1291
- `templates/round1/05_source_group_d3_recent.sql`  sha256 `0e612901e6d5ff6701a5d9bfaa29a297f8b7985a92c3a684c3eba8dccfb947a0`  bytes 930
- `templates/round1/06_paid_vs_organic.sql`  sha256 `9a8f42d1ea69675c19777d3cd5d0ccd84eee88b338d30a6efe380997c7b33f5b`  bytes 2107
- `templates/round1/07_legion_fb_campaign_d30.sql`  sha256 `24648feeefa80eca6f046a1857f9581bd34acf212437949f78ea771e31ed5f46`  bytes 1099
- `templates/round1/08_paid_organic_d3_recent.sql`  sha256 `7d215708fd676071b17e8a37049a0d333d5dba32902c98907e21000160fa48cb`  bytes 1855
- `templates/round1/README.md`  sha256 `7b3ae0465a52419ac48bfe15e4007203f32228630c43aeecaf100b346fdf811f`  bytes 454

## SQL 模板（仅查询形状）multiplier_trend_20261022
- 条数：18
- `templates/multiplier_trend_20261022/README.md`  sha256 `c2e1d71cca7a471db22ea9cac0e298c6b303cd27c13df4457e5d4026c044a011`  bytes 2587
- `templates/multiplier_trend_20261022/sql/gen.py`  sha256 `dfd64c315ea6b19985b8cda76865cb49bf897c18eb6a003234a380b4095b63a8`  bytes 3149
- `templates/multiplier_trend_20261022/sql/q0_asof.sql`  sha256 `b4f45d7ac9da04a033ab60fb1c2436ff1aec7ad648eac7825a97bd8cc54e36b2`  bytes 587
- `templates/multiplier_trend_20261022/sql/q0b_daily_tail.sql`  sha256 `bcc123b7602662508d8b988f60ce0ec5e7e8b6a06bce31e55efe371f1bd17ad5`  bytes 446
- `templates/multiplier_trend_20261022/sql/q0c_hygiene.sql`  sha256 `a1ab51138373d9180b0b3ee51366e8144ff23c186f934b789bf2da7697827507`  bytes 449
- `templates/multiplier_trend_20261022/sql/q0d_country.sql`  sha256 `cf893f2edc3adc0961da07d3eac08d070de87be3586cc64b2ba72d94d1484ef9`  bytes 424
- `templates/multiplier_trend_20261022/sql/q0e_dims.sql`  sha256 `93beb095d2476b59ab71038981f77593918f40b0063ab003cc1260b221ff9417`  bytes 585
- `templates/multiplier_trend_20261022/sql/q0f_fpdw_probe.sql`  sha256 `ca78537fcaaf474c5843240bcbba49df382d202cac68ddfcf8337c00337b179d`  bytes 64
- `templates/multiplier_trend_20261022/sql/q1_month_sg.sql`  sha256 `07fdf25baf8204bcfbee87462f213be9b2688f4a1f3c2fbca3b702facb18dbf8`  bytes 3136
- `templates/multiplier_trend_20261022/sql/q2_month_geo_os.sql`  sha256 `b5f153ffc2d61b4f67c39f15a78350cc55bad20105593c6ae03702feaf119da4`  bytes 3539
- `templates/multiplier_trend_20261022/sql/q3_month_opt.sql`  sha256 `460ec550cfe9751c35d38c3f8254c54567b3dd72bd5bda518a8177e11ce4bf2f`  bytes 2307
- `templates/multiplier_trend_20261022/sql/q4_daily_glb.sql`  sha256 `63c5366536e3796511231c89a3182f9d5ecd33dff08365868630fc9bc79c2969`  bytes 1016
- `templates/multiplier_trend_20261022/sql/q4_daily_leg.sql`  sha256 `74b3d71f463228682929d7846a167592e9a5603d09f57cdf29ed1db6d679d218`  bytes 1028
- `templates/multiplier_trend_20261022/sql/q5_fpdw_month.sql`  sha256 `e1608b476c3926b579b92344c452211f9a622a8f3fd9602d2de1339893e40b2c`  bytes 1163
- `templates/multiplier_trend_20261022/sql/run.sh`  sha256 `04352c270167bda25da481f3798f521d55fc60734010efe7b98f3f9967be38f4`  bytes 925
- `templates/multiplier_trend_20261022/sql/tmpl_attr.txt`  sha256 `c2f3cd09042358ea9af33506dd37ed9a6190b96e7196f39f44e8d79d4d8c3da4`  bytes 973
- `templates/multiplier_trend_20261022/sql/tmpl_measures.txt`  sha256 `165d15428256cb11cd17f2e5019215acb46f272bfd9312c3dd9f35f2e16ef770`  bytes 1270
- `templates/multiplier_trend_20261022/sql/x1_round1_overall_rerun.sql`  sha256 `157034de1486d6eaa1240432c9d7d963c55aff4e5d313c8784be29d141019a22`  bytes 1638

