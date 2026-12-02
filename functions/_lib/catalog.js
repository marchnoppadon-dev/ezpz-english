// Course + price catalog (config/catalog.json; wrangler bundles the JSON into the functions).
import catalog from "../../config/catalog.json";

export const CURRENCY = catalog.currency;
export const COURSES = catalog.courses;
export const LINE_OA = catalog.line_oa || null; // manual sales chat (empty = not shown)
export const LINE_OA_ID = catalog.line_oa_id || null; // "@xxxx": opens the chat with the order number typed in
export const courseById = (id) => COURSES.find((c) => c.id === id) || null;
export const courseOfBundle = (bundle) => COURSES.find((c) => c.bundles.includes(bundle)) || null;
// What the page may know: price per course (null = not on sale yet).
export const publicCatalog = () => Object.fromEntries(COURSES.map((c) => [c.id, { price: c.price, currency: CURRENCY }]));
