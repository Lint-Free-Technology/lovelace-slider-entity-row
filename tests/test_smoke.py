from pathlib import Path

from playwright.sync_api import Page


def test_row_registers_and_renders(page: Page):
    page.set_content("<html><body></body></html>")
    page.evaluate("""() => {
      customElements.define('ha-slider', class extends HTMLElement {
        constructor() {
          super();
          this.attachShadow({ mode: 'open' });
          this.updateComplete = Promise.resolve();
        }
      });
    }""")
    bundle = Path(__file__).resolve().parent.parent / "dist/slider-entity-row.js"
    page.add_script_tag(path=str(bundle))
    result = page.evaluate("""async () => {
      const row = document.createElement('slider-entity-row');
      row.setConfig({ entity: 'input_number.volume', full_row: true });
      row.hass = { states: { 'input_number.volume': {
        entity_id: 'input_number.volume', state: '25',
        attributes: { mode: 'slider', min: 0, max: 100, step: 1 }
      } } };
      document.body.appendChild(row);
      await row.updateComplete;
      return {
        registered: !!customElements.get('slider-entity-row'),
        value: row.shadowRoot.querySelector('ha-slider').value,
        state: row.shadowRoot.querySelector('.state').textContent.trim(),
      };
    }""")
    assert result == {"registered": True, "value": 25, "state": "25"}
