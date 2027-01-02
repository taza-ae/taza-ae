export type Topic = "pressure" | "pay" | "cost" | "supply" | "yield";
export const topics: readonly Topic[];
export const feed: string;
export interface Point {readonly month:string; readonly value:number}
export interface Series {
 readonly topic: Topic; readonly title:string; readonly unit:string; readonly definition:string;
 readonly source:string; readonly doi:string; readonly edition:string; readonly credit:string;
 readonly csv:string; readonly notice:string; readonly limitations:string;
 readonly points:readonly Point[]; readonly latest:Point;
 html():string; markdown():string;
}
export function fromData(topic:Topic, catalog:unknown, records:unknown):Series;
export function load(topic:Topic, options?:{signal?:AbortSignal}):Promise<Series>;
