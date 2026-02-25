import axios from 'axios';
import {
  ApiWrapper,
  DisseminationData,
  Filters,
  GeographyData,
  InterestsData,
  LearnerDetailData,
  LearnerListData,
  SummaryData,
} from '../types';

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api';
const client = axios.create({ baseURL: API_BASE });

const toParams = (params: Record<string, string | number | undefined>) => {
  const out = new URLSearchParams();
  Object.entries(params).forEach(([k, v]) => {
    if (v !== undefined && v !== '') out.set(k, String(v));
  });
  return out.toString();
};

export const getSummary = async (filters: Filters) => (await client.get<ApiWrapper<SummaryData>>(`/summary?${toParams(filters)}`)).data;
export const getDissemination = async (filters: Filters) => (await client.get<ApiWrapper<DisseminationData>>(`/dissemination?${toParams(filters)}`)).data;
export const getInterests = async (filters: Filters) => (await client.get<ApiWrapper<InterestsData>>(`/interests?${toParams(filters)}`)).data;
export const getGeography = async (filters: Filters) => (await client.get<ApiWrapper<GeographyData>>(`/geography?${toParams(filters)}`)).data;
export const getLearners = async (filters: Filters, page = 1, limit = 20, search?: string) =>
  (await client.get<ApiWrapper<LearnerListData>>(`/learners?${toParams({ ...filters, page, limit, search })}`)).data;
export const getLearner = async (id: string) => (await client.get<ApiWrapper<LearnerDetailData>>(`/learner/${id}`)).data;
