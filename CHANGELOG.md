### [20.0.3-beta.0](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v20.0.2...v20.0.3-beta.0) (2026-12-31)


### 🐞 Bug Fixes

* Console error this.hass.translationMetadata.translations is undefined in HA 2027.1.0 ([#153](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/153)) ([53e888d](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/53e888d1ac2fed3c90cd5affa8c59db42081b2e7)), closes [#151](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/151)

### ⚙️ Miscellaneous

* Migrate from rollup to rolldown for build ([#152](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/152)) ([1021392](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/10213929d44084d5746fd08b8ed017ee7791ecbb))

### [20.0.2](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v20.0.1...v20.0.2) (2026-11-05)


### ⚙️ Miscellaneous

* Update dependencies ([7a6fc92](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/7a6fc92830cb17142cb67864173de27c233863fc))
* Update readme and test version for Home Assistant 2026.11.0 ([c042e4c](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/c042e4c71b52a8bebed4d686c24742dd67df72cd))

## [20.0.1](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v20.0.0...v20.0.1) (2026-10-05)


### ⚙️ Miscellaneous

* Migrate release workflow tooling from semantic-release to focussed github actions. ([f7c7f5d](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/f7c7f5dc6a6ec8aefb2a383030dee1bc9b58de4c))

## [20.0.0](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v19.0.2...v20.0.0) (2026-08-05)

### ⚠ BREAKING CHANGES

* Home Assistant 2026.8.0 or greater required.

### ⚙️ Miscellaneous

* Migrate `state_color` to `color` for generic row config. Support `color` on icon in full row. `state_color: true` is migrated to `color: state`. `state_color: false` is migrated to `color: none`.  These changes reflect changes in Home Assistant 2026.8.0. ([7574a69](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/7574a69bce339bb47775288124ec68b7a19649ba))
* Set minimum HA Version to 2026.8.0.dev0 so HACS will allow against dev builds and greater. ([cacedaf](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/cacedafb8705d6fca1ee877e8c387de6b7ec46f8))

## [19.0.2](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v19.0.1...v19.0.2) (2026-06-18)

### 📦 Dependency Upgrades

* Bump @babel/core to 8.0.1 and @babel/preset-env from 7.29.7 to 8.0.2 managing plugin overrides ([#60](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/60)) ([3e6c3bf](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/3e6c3bfcc6013113b317e2eb74318a171c88dd46))
* Bump @babel/core to 8.0.1 and @babel/preset-env from 7.29.7 to 8.0.2 managing plugin overrides ([#60](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/60)) ([#61](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/61)) ([b973ba4](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/b973ba4290625580cf0f005160b415bca4ef9e8d))

## [19.0.1](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v19.0.0...v19.0.1) (2026-06-16)

### 📦 Dependency Upgrades

* Build dependency updates ([5e59196](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/5e5919646c9c68612b1033a3858721d9adf2c69f))

### ⚙️ Miscellaneous

* Bump Home Assistant version to 2026.6.3. ([61f20f0](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/61f20f0e275a3953cfae9ad245a08542e77ea628))

## [19.0.0](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v18.1.0...v19.0.0) (2026-05-17)

### ⚠ BREAKING CHANGES

* `--slider-entity-row-box-shadow` renamed to `--slider-entity-row-thumb-box-shadow`
* `grow` option now defaults to `true` to better align rows when `hide_state` is `true`. Set `grow: false` to not grow slider.

### ⭐ New Features

* Adapt to changes in entity toggle with 2026.5.1. Add state min-width CSS var ([2bd2338](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/2bd23389d701087c0e6efce94d2fe7a90815c088))
* Add CSS slider vars for track/indicator/thumb theme colors ([#33](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/33)) ([862190c](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/862190c8e0acbcf032e44b3b4ca9dd877a427057)), closes [#29](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/29)
* Add CSS var for slider padding ([eb29bcf](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/eb29bcf190598cef8740c549be09f62bda161199))
* Allow for setting slider tooltip distance in config (default 20). Allow for styling of slider tooltip with CSS variables. ([31cc252](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/31cc25261bc09f616dff5bb4dc6540f379269e6b)), closes [#37](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/37)
* Slider thumb hover/pressed effect with opacity being able to be set by theme CSS vars. ([191fe0b](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/191fe0b65be4e66995e91da6d53be75270dcf432)), closes [#30](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/30)

### 🐞 Bug Fixes

* Add missing `grow` option to the row editor ([#32](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/32)) ([a1d46a3](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/a1d46a34629d6dd136fe288d2bf8629017bc9ec0))

### 📔 Documentation

* Add README theme example and screenshot scenario for slider CSS variables ([#35](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/35)) ([341b914](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/341b91448042a1ead45e7ee2d18bcc45d336c111))

### ⚙️ Miscellaneous

* Adjust left right padding of slider so thumb lines up with state / switch ([f21e8c5](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/f21e8c5dc1e6117f5da2f54e4b51cc20bc0291db))
* Default `grow` to `true` for slider rows ([#28](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/28)) ([b401fdc](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/b401fdcc0a6dc7bf06089b8a35e5a23365710cdc)), closes [#27](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/27)
* Migrate from legacy devcontainer/docker tests to ha-testcontainer scenario-based visual pipeline ([#26](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/26)) ([4cca881](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/4cca881ba07315a3f290ae72038108f89dbc8428))
* Rename CSS var `--slider-entity-row-box-shadow` to `--slider-entity-row-thumb-box-shadow` ([22524f3](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/22524f3288082738facbfc05b25e600d89d348c5))

## [18.1.0](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v18.0.1...v18.1.0) (2026-05-07)

### ⭐ New Features

* add single thumb size to CSS vars to simplify for circular thumb ([9a667a1](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/9a667a1b1104637ba3559669dc9feda47d8a1899)), closes [#19](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/19)
* Add theme vars for slider thumb size, track thickness, and thumb shadow ([#22](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/22)) ([3c5ef93](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/3c5ef93ac4ca24d578b7cadb32a351aef4caaf99))

### 🐞 Bug Fixes

* Restore state min-width: 45px to realign toggle after 2026.5.0 ([3bfeecb](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/3bfeecb49d01c6226413f652a2aed49f761e74da))

### ⚙️ Miscellaneous

* Support `color_temp_kelvin` as a first-class light attribute keeping `color_temp` as legacy alias ([[#21](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/21)](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/issues/21)) ([e2836d4](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/e2836d4aaf02f5192099776e10a43aaf60e1076a))

## [18.0.1](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v18.0.0...v18.0.1) (2026-05-04)

### 📦 Dependency Upgrades

* Update typescript to v6 and various security and build dependency updates ([b56fa75](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/b56fa753a4f4cad349c4014427b708f183abd247))

## [18.0.0](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/compare/v17.9.9...v18.0.0) (2026-05-04)

### ⭐ New Features

* **major:** Implement semantic release for build release ([b0645bf](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/b0645bfa5cf94122b948c096f05fa70b7190c7de))

### 🐞 Bug Fixes

* Toggle broken in Home Assistant 2026.5.0b0 ([d27b751](https://github.com/Lint-Free-Technology/lovelace-slider-entity-row/commit/d27b7519a1673485779817ec18b676f77d9e6838))
