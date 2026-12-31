from pathlib import Path

from playwright.sync_api import Page


def test_slider_direction_without_translation_metadata(page: Page):
    page.set_content("<html dir='rtl'><body></body></html>")
    # Match ha-slider's direction initialization when it connects to the DOM.
    page.evaluate("""() => {
      customElements.define('ha-slider', class extends HTMLElement {
        constructor() {
          super();
          this.attachShadow({ mode: 'open' });
          this.updateComplete = Promise.resolve();
        }
        connectedCallback() { this.dir = document.documentElement.dir; }
      });
    }""")
    bundle = Path(__file__).resolve().parent.parent / "dist/slider-entity-row.js"
    page.add_script_tag(path=str(bundle))
    directions = page.evaluate("""async () => {
      const row = document.createElement('slider-entity-row');
      const entity = { entity_id: 'input_number.volume', state: '25',
        attributes: { mode: 'slider', min: 0, max: 100, step: 1 } };
      row.hass = { states: { [entity.entity_id]: entity } };
      row.setConfig({ entity: entity.entity_id, full_row: true });
      document.body.appendChild(row);
      await row.updateComplete;
      const slider = () => row.shadowRoot.querySelector('ha-slider');
      const result = [slider().dir];
      row.setConfig({ entity: entity.entity_id, full_row: true, dir: 'ltr' });
      row.requestUpdate();
      await row.updateComplete;
      result.push(slider().dir);
      document.documentElement.dir = 'ltr';
      row.setConfig({ entity: entity.entity_id, full_row: true, dir: 'rtl' });
      row.requestUpdate();
      await row.updateComplete;
      result.push(slider().dir);
      row.setConfig({ entity: entity.entity_id, full_row: true });
      row.requestUpdate();
      await row.updateComplete;
      result.push(slider().dir);
      document.documentElement.removeAttribute('dir');
      row.requestUpdate();
      await row.updateComplete;
      result.push(slider().dir);
      return result;
    }""")
    assert directions == ["rtl", "ltr", "rtl", "ltr", "ltr"]
