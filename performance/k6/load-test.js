import http from 'k6/http';
import { check, sleep } from 'k6';

const URL = 'http://127.0.0.1:8765/api/products';
const EXPECTED = {
    'Samsung galaxy s6': 360,
    'Sony vaio i5': 790,
    'Iphone 6 32gb': 790,
    'Samsung galaxy s7': 800,
};

export const options = {
    scenarios: {
        catalogo: {
            executor: 'constant-vus',
            vus: 10,
            duration: '30s',
            gracefulStop: '10s',
        },
    },
    thresholds: {
        http_req_failed: ['rate<0.01'],
        http_req_duration: ['avg<1000', 'p(95)<2000'],
        checks: ['rate==1'],
    },
    summaryTrendStats: ['avg', 'min', 'med', 'max', 'p(90)', 'p(95)'],
    summaryTimeUnit: 'ms',
};

export default function () {
    const response = http.get(URL, {
        timeout: '5s',
        redirects: 0,
        tags: { name: 'GET /api/products' },
    });
    let catalogo = null;
    try {
        catalogo = response.json();
    } catch (_) {
        // Una respuesta no JSON debe fallar la validacion funcional.
    }

    check(response, {
        'HTTP 200': (r) => r.status === 200,
        'Content-Type JSON': (r) =>
            String(r.headers['Content-Type'] || '').includes('application/json'),
        'catalogo completo y precios correctos': () => {
            if (!catalogo || !Array.isArray(catalogo.products) ||
                catalogo.total !== 4 || catalogo.products.length !== 4) return false;
            const names = new Set(catalogo.products.map((p) => p.name));
            return names.size === 4 && catalogo.products.every((p) =>
                Object.prototype.hasOwnProperty.call(EXPECTED, p.name) &&
                p.price === EXPECTED[p.name] && p.currency === 'USD');
        },
    });
    sleep(1);
}
